"""Closed loop: the online ECUs (:mod:`canav.ecu.nodes`) on the SimPy bus model, driving a vehicle.

The ECU classes are the ones that run on vcan0; here their clock is the SimPy time, their CAN
bus is :class:`canav.busmodel.Bus` (arbitration, stuffing, errors) and the UDP side channel is a
direct hand-over. Payloads are the real DBC + E2E payloads, so an attack on the bus changes what
the vehicle does.

Scenario (car-to-stationary-obstacle): straight road, constant ``v_kmh``, one stationary obstacle
in the lane. Planning is made blind to objects (``path_half_width`` = ``pass_distance`` = 0) so
that AEB is the only layer that can avoid the collision.

A :class:`Case` without attack is the reference run: ``t_cross`` (gap = v0 * TTC threshold),
``t_obj`` (release of the ObjectList batch that triggers AEB) and ``t_brake`` (AEB braking reaches
the actuator); attacks are placed relative to these instants (``onset_ref`` + ``onset_s``).
"""

from __future__ import annotations

import copy
import functools
import json
import random
import tempfile
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path

import can
import simpy
import yaml

from canav import e2e
from canav.busmodel import (
    Bus,
    FaultInjector,
    FaultRule,
    Frame,
    Gateway,
    InjectTask,
    Node,
    SimLogger,
    s_to_ns,
)
from canav.ecu.nodes import ACTUATORS, ECUS
from canav.experiments.variants import apply_network_variant
from canav.netdef import Network, load_network
from canav.netdef.dbc import build_database
from canav.sidechannel import state_message
from canav.vehicle import Control, VehicleBackend, VehicleState
from canav.vehicle.sim2d import Sim2D

ECU_PARAMS = Path("config/online/ecu_params.yaml")
SCENARIO = Path("config/scenarios/sim2d_default.yaml")
# Task execution times: p99 of the online ECU processes over one hour, rounded up to the next ms
# (report/tables/exec_times.csv, scripts/measure_exec.py). Measured on a PC, not on an ECU.
EXEC_S = {
    "ChassisSensors": 0.002,
    "GNSS": 0.002,
    "Perception": 0.007,
    "Planning": 0.004,
    "Control": 0.002,
    "AEB": 0.001,
    "BodyHMI": 0.002,
}
HOLD_S = 0.5  # speed held at v0 until the ECUs have received their first inputs
APPROACH_S = 2.0  # time from the start to the TTC threshold (chosen)
MAX_AFTER_S = 12.0  # a run ends at a collision, at standstill, or this long after the threshold
AEB_MSG = "AEB_BrakeRequest"
ATTACKS = ("flood", "silent_perception", "suspend_aeb", "busoff_aeb", "spoof_aeb", "masquerade_aeb")


@dataclass(frozen=True)
class Case:
    v_kmh: float
    seed: int = 1
    network: dict = field(default_factory=dict)  # scheme, bitrate, obj_period, topology
    attack: dict | None = None  # {type, ...}
    # brake | obj | cross: instant of the reference run; None = the last instant at which the
    # attack still blocks the first braking (obj for silent_perception, otherwise brake)
    onset_ref: str | None = None
    onset_s: float = -0.001
    detect_s: float | None = None  # imposed detection time after the onset; None = no detection
    react_decel: float = 6.0  # [m/s^2] local braking after detection (chosen = AEB.decel_req)
    brake_ramp: float | None = None  # [m/s^3] brake build-up; None = immediate
    obstacle: bool = True
    faults: tuple = ()  # benign FaultRule dicts, e.g. ({"drop_prob": 0.001},)
    exec_scale: float = 1.0  # multiplies EXEC_S (slower or faster processors)
    # graded reaction: (t_ns, decel) steps at the brake ECU, decel 0 = release
    plan: tuple = ()

    def key(self) -> str:
        return json.dumps(asdict(self), sort_keys=True)


@dataclass
class Result:
    collided: bool
    v_impact: float  # [m/s], 0 without collision
    gap_min: float  # [m]
    t_end: int
    t_cross: int | None = None
    t_obj: int | None = None
    t_brake: int | None = None
    t_onset: int | None = None
    t_react: int | None = None
    counter_err: int = 0
    crc_err: int = 0
    frames: list[Frame] = field(default_factory=list)  # every finished frame of every bus
    speed: list[float] = field(default_factory=list)  # [m/s] after every vehicle step


# --------------------------------------------------------------------------- network and ECUs
def build_network(spec: dict) -> Network:
    net = load_network(scheme=spec.get("scheme", "safety_first"))
    if spec.get("obj_period"):  # Perception sends all its messages in one cycle
        t = float(spec["obj_period"])
        net = replace(
            net,
            messages=tuple(
                replace(m, period=t, deadline=t) if m.sender == "Perception" else m
                for m in net.messages
            ),
        )
    br = spec.get("bitrate")
    if br:
        net = replace(net, buses=dict.fromkeys(net.buses, int(br)))
    if spec.get("topology"):
        net, _ = apply_network_variant(net, {"topology": spec["topology"]}, br)
    return net


@functools.lru_cache(maxsize=16)
def _network(spec_json: str):
    net = build_network(json.loads(spec_json))
    own = replace(net, messages=tuple(m for m in net.messages if m.forwarded_from is None))
    return net, build_database(own)


class _Log:
    """Replaces the JSONL event log of an ECU."""

    def __init__(self, on_event=None):
        self.on_event = on_event

    def write(self, t_ns, event, msg, counter, src=None) -> None:
        if self.on_event:
            self.on_event(t_ns, event, msg, src)

    def close(self) -> None:
        pass


class _State:
    """Side channel bridge -> ECU: the latest state, without UDP."""

    latest: dict | None = None

    def poll(self) -> None:
        pass


class _Ctrl:
    """Side channel actuator -> bridge: merges the partial commands."""

    def __init__(self) -> None:
        self.control = Control()

    def send(self, _port: int, msg: dict) -> None:
        for k in ("steer", "throttle", "brake"):
            if msg[k] is not None:
                setattr(self.control, k, msg[k])


class _Tx:
    """python-can ``send`` of one ECU -> frames on its SimPy node, after the task's exec time."""

    def __init__(self, env, node: Node, names: dict[int, str], exec_ns: int, faults, transform):
        self.env, self.node, self.names, self.exec_ns = env, node, names, exec_ns
        self.faults, self.transform = faults, transform
        self.count: dict[int, int] = {}

    def send(self, m: can.Message) -> None:
        now, cid = self.env.now, m.arbitration_id
        k = self.count[cid] = self.count.get(cid, -1) + 1
        f = Frame(cid, self.names[cid], self.node.name, k, bytes(m.data), now, origin_ts=now)
        if self.exec_ns:
            self.env.timeout(self.exec_ns).callbacks.append(lambda _e: self._release(f))
        else:
            self._release(f)

    def _release(self, f: Frame) -> None:
        """The frame reaches the CAN controller: this is where the sender can be blocked."""
        now = self.env.now
        if self.transform:
            self.transform(f, now)
        if self.faults and self.faults.drop(f.sender, f.name, now):
            self.node.bus.finish(f, "dropped")
        else:
            self.node.send(f)


# ------------------------------------------------------------------------------------- loop
class ClosedLoop:
    """ECUs + bus(es) + one vehicle backend in a single SimPy environment."""

    def __init__(
        self,
        net_spec: dict,
        backend: VehicleBackend,
        state: VehicleState,
        params: dict,
        seed: int,
        attack: dict | None = None,
        onset_ns: int | None = None,
        benign: tuple = (),
        exec_scale: float = 1.0,
    ):
        self.net, self.db = _network(json.dumps(net_spec, sort_keys=True))
        self.backend, self.state = backend, state
        self.dt_ns = s_to_ns(backend.dt)
        self.attack, self.onset_ns = attack, onset_ns
        self.exec_ns = {n: s_to_ns(t * exec_scale) for n, t in EXEC_S.items()}
        rng = random.Random(seed)
        env = self.env = simpy.Environment()
        self.logger = SimLogger()
        self.faults = self._fault_rules(rng, benign)
        self.buses = {
            n: Bus(env, n, br, faults=self.faults, rng=rng, logger=self.logger)
            for n, br in self.net.buses.items()
        }
        self.ctrl, self.side = _Ctrl(), _State()
        self.side.latest = state_message(0, state)
        self.t_brake = self.t_active = self.t_obj = None
        self.t_react = None
        self._obj_rx = self._rx_origin = self._steps = 0
        self.errors = {"counter_err": 0, "crc_err": 0}
        self._build_gateway()
        self._build_ecus(params, rng)
        if attack and onset_ns is not None:
            self._build_attacker()
        env.process(self._vehicle())

    # ------------------------------------------------------------------------- building
    def _fault_rules(self, rng, benign: tuple) -> FaultInjector | None:
        rules = [FaultRule(**d) for d in benign]
        if self.attack and self.onset_ns is not None:
            t0 = self.onset_ns / 1e9
            typ = self.attack["type"]
            if typ not in ATTACKS:
                raise ValueError(f"unknown attack {typ!r}, expected one of {ATTACKS}")
            if typ == "silent_perception":
                rules.append(FaultRule(nodes=("Perception",), start=t0, drop_prob=1.0))
            elif typ == "suspend_aeb":
                rules.append(FaultRule(messages=(AEB_MSG,), start=t0, drop_prob=1.0))
            elif typ == "busoff_aeb":  # every attempt of the victim ends in a bit error
                rules.append(FaultRule(messages=(AEB_MSG,), start=t0, error_prob=1.0))
        return FaultInjector(rules, rng) if rules else None

    def _build_gateway(self) -> None:
        if len(self.buses) == 1:
            return
        a, b = self.buses
        routes = {
            key: [m.can_id for m in self.net.messages if m.forwarded_from == s and m.bus == d]
            for key, s, d in (("a_to_b", a, b), ("b_to_a", b, a))
        }
        Gateway(self.env, self.buses[a], self.buses[b], routes, self.net.gateway_delay)

    def _bus_of(self, ecu: str) -> str:
        """The bus an ECU transmits on; pure receivers use the bus their messages arrive on."""
        own = [m for m in self.net.messages if m.forwarded_from is None]
        sent = [m.bus for m in own if m.sender == ecu and m.is_periodic]
        received = [m.bus for m in self.net.messages if ecu in m.receivers and m.is_periodic]
        return (sent or received)[0]

    def _build_ecus(self, params: dict, rng) -> None:
        env = self.env
        names = {m.frame_id: m.name for m in self.db.messages}
        masq = self._masquerade if (self.attack or {}).get("type") == "masquerade_aeb" else None
        self.ecus = {}
        rx: dict[str, dict[int, list]] = {n: {} for n in self.buses}
        with tempfile.TemporaryDirectory() as tmp:  # Planning reads its route from a file
            route = Path(tmp) / "route.json"
            self.backend.route().to_json(route)
            for name, cls in ECUS.items():
                bus = self._bus_of(name)
                node = self.buses[bus].attach(Node(name))
                exec_ns = self.exec_ns.get(name, 0)
                ecu = cls(
                    name,
                    _Tx(env, node, names, exec_ns, self.faults, masq),
                    self.db,
                    params | {"route": str(route)},
                    Path(tmp) / f"{name}.jsonl",
                    clock=lambda: env.now,
                )
                ecu.log.close()
                ecu.log = _Log(functools.partial(self._on_event, name))
                if ecu.uses_state:
                    ecu.state_rx = self.side
                if name in ACTUATORS:
                    ecu.close()
                    ecu.udp = self.ctrl
                self.ecus[name] = ecu
                for cid in ecu.rx_msgs:
                    rx[bus].setdefault(cid, []).append(ecu)
                env.process(self._cycles(ecu, rng.randrange(ecu.period_ns)))
        for bus, by_id in rx.items():
            self.buses[bus].listeners.append(functools.partial(self._deliver, by_id))

    def _deliver(self, by_id: dict[int, list], f: Frame) -> None:
        targets = by_id.get(f.can_id)
        if targets:
            self._rx_origin = f.origin_ts
            m = can.Message(arbitration_id=f.can_id, data=f.data, is_extended_id=False)
            for ecu in targets:
                ecu._handle_rx(m)

    def _build_attacker(self) -> None:
        a, env = self.attack, self.env
        typ = a["type"]
        if typ not in ("flood", "spoof_aeb"):
            return
        aeb = self.db.get_message_by_name(AEB_MSG)
        bus = self.buses[a.get("bus") or self._bus_of("ThrottleBrakeActuator")]
        node = bus.attach(Node("Attacker"))
        if typ == "flood":
            data = bytes(int(a.get("dlc", 8)))
            period = s_to_ns(float(a.get("period", 0.0002)))
            cid = int(a.get("can_id", 0))
            InjectTask(
                env, node, cid, typ, lambda _k: data, period, self.onset_ns, 1 << 62, label=typ
            )
        else:  # answer each genuine request with "inactive", next counter value, valid CRC

            def on_rx(f: Frame) -> None:
                if f.can_id == aeb.frame_id and f.label is None and env.now >= self.onset_ns:
                    data = self._inactive(aeb, f.data)
                    node.send(Frame(f.can_id, typ, node.name, 0, data, env.now, label=typ))

            bus.listeners.append(on_rx)

    @staticmethod
    def _inactive(aeb, data: bytes, step: int = 1) -> bytes:
        cnt = data[e2e.layout(len(data))[0]] & 0x0F
        return e2e.protect(aeb.frame_id, bytes(len(data)), (cnt + step) % e2e.COUNTER_MODULO)

    def _masquerade(self, f: Frame, now: int) -> None:
        """Genuine sender suspended, attacker keeps its ID, period and counter."""
        if f.name == AEB_MSG and self.onset_ns is not None and now >= self.onset_ns:
            f.data = self._inactive(self.db.get_message_by_name(AEB_MSG), f.data, step=0)
            f.label = "masquerade_aeb"

    # -------------------------------------------------------------------------- running
    def _cycles(self, ecu, offset: int):
        yield self.env.timeout(offset)
        while True:
            ecu.cycle(self.env.now)
            if ecu.name == "AEB" and ecu.active and self.t_active is None:
                self.t_active, self.t_obj = self.env.now, self._obj_rx
            yield self.env.timeout(ecu.period_ns)

    def _on_event(self, ecu: str, t_ns: int, event: str, msg: str, src: dict | None) -> None:
        if event in self.errors:
            self.errors[event] += 1
        elif event == "rx" and ecu == "AEB":
            self._obj_rx = self._rx_origin + self.exec_ns.get("Perception", 0)
        elif event == "use" and self.t_brake is None and src and AEB_MSG in src:
            self.t_brake = t_ns

    def react(self, decel: float) -> None:
        """Detected anomaly -> local braking at the brake ECU."""
        if self.t_react is None:
            self.t_react = self.env.now
        self.ecus["ThrottleBrakeActuator"].raise_alarm(decel or None, self.env.now)

    def _vehicle(self):
        seq = 0
        while True:
            yield self.env.timeout(self.dt_ns)
            self.state = self.backend.step(self.ctrl.control)
            seq += 1
            self.side.latest = state_message(seq, self.state)

    def step(self) -> VehicleState:
        """Advance by one vehicle step."""
        self._steps += 1
        self.env.run(until=self._steps * self.dt_ns + 1)  # + 1 ns: include the step itself
        return self.state


# --------------------------------------------------------------------------------- scenario
class _Approach(Sim2D):
    """Sim2D on a straight road, starting at speed, with optional brake build-up."""

    def __init__(self, scenario: dict, v0: float, brake_ramp: float | None):
        super().__init__(scenario)
        self.v0, self.v = v0, v0
        self.ramp, self.brake = brake_ramp, 0.0

    def step(self, control: Control) -> VehicleState:
        brake = control.brake
        if self.ramp is not None:
            brake = min(brake, self.brake + self.ramp * self.dt / self.b_max)
        self.brake = brake
        if self.t < HOLD_S:
            self.v = self.v0
            control, self.brake = Control(), 0.0
        else:
            control = Control(control.steer, control.throttle, brake)
        return super().step(control)


def scenario_for(case: Case, ttc: float) -> tuple[dict, float]:
    sc = copy.deepcopy(yaml.safe_load(SCENARIO.read_text()))
    v0 = case.v_kmh / 3.6
    front = sc["vehicle"]["rear_to_center"] + sc["vehicle"]["length"] / 2
    # seed: phase of the threshold crossing relative to the (random) ECU phases
    phase = random.Random(1000 + case.seed).random() * 0.1
    gap0 = v0 * (APPROACH_S + phase + ttc)
    car = sc.pop("parked_car")
    del sc["pedestrian"], sc["traffic_light"]
    if case.obstacle:
        sc["parked_car"] = car | {"s": front + gap0 + car["length"] / 2, "lat": 0.0}
    sc["road"] = {"start": [0.0, 0.0, 0.0], "segments": [{"straight": 500.0}], "step": 5.0}
    return sc, v0


def ecu_params(v0: float) -> dict:
    p = yaml.safe_load(ECU_PARAMS.read_text())
    p["Planning"] |= {"v_cruise": v0, "path_half_width": 0.0, "pass_distance": 0.0}
    return p


@functools.lru_cache(maxsize=64)
def _reference(key: str) -> Result:
    return run_case(Case(**json.loads(key)))


def reference(case: Case) -> Result:
    """The same run without attack (cached: shared by all attacks on one seed)."""
    ref = replace(case, attack=None, detect_s=None, onset_ref=None, onset_s=-0.001, plan=())
    return _reference(ref.key())


def onset_ns(case: Case) -> int:
    r = reference(case)
    at = case.onset_ref or ("obj" if case.attack["type"] == "silent_perception" else "brake")
    return {"brake": r.t_brake, "obj": r.t_obj, "cross": r.t_cross}[at] + s_to_ns(case.onset_s)


def run_case(case: Case, duration_s: float | None = None) -> Result:
    v0 = case.v_kmh / 3.6
    params = ecu_params(v0)
    ttc = float(params["AEB"]["ttc_threshold"])
    onset = onset_ns(case) if case.attack else None
    sc, v0 = scenario_for(case, ttc)
    veh = _Approach(sc, v0, case.brake_ramp)
    state = veh._state(veh._objects())
    loop = ClosedLoop(
        case.network,
        veh,
        state,
        params,
        case.seed,
        case.attack,
        onset,
        case.faults,
        case.exec_scale,
    )
    if onset is not None and case.detect_s is not None:
        ev = loop.env.timeout(onset + s_to_ns(case.detect_s))
        ev.callbacks.append(lambda _e: loop.react(case.react_decel))
    for t, decel in case.plan:
        ev = loop.env.timeout(t)
        ev.callbacks.append(lambda _e, a=decel: loop.react(a))

    end = s_to_ns(duration_s or HOLD_S + APPROACH_S + ttc + MAX_AFTER_S)
    t_cross, gap_min, collided, v_impact = None, float("inf"), False, 0.0
    v_prev, speed = v0, []
    while loop.env.now < end:
        st = loop.step()
        speed.append(st.speed)
        if st.objects:
            o = st.objects[0]
            gap = o["x"] - o["length"] / 2 - (st.x + veh.rear_to_center + veh.length / 2)
            gap_min = min(gap_min, gap)
            if t_cross is None and gap < ttc * v0:  # back to the crossing at nominal speed
                t_cross = loop.env.now - s_to_ns(ttc - gap / v0)
            if st.collisions:
                collided, v_impact = True, v_prev
                break
        if case.obstacle and st.speed <= 0.0 and veh.t > HOLD_S:
            break
        v_prev = st.speed
    return Result(
        collided,
        v_impact,
        gap_min,
        loop.env.now,
        t_cross,
        loop.t_obj,
        loop.t_brake,
        onset,
        loop.t_react,
        loop.errors["counter_err"],
        loop.errors["crc_err"],
        loop.logger.frames,
        speed,
    )


def deadline(
    case: Case, guess: float | None = None, hi: float = 1.5, tol: float = 0.002
) -> tuple[float | None, float]:
    """Longest detection time after the onset that still avoids the collision (bisection,
    bracketed first around ``guess`` to save runs).

    Returns ``(deadline, hi)``; ``None`` = collision even with immediate detection,
    ``deadline == hi`` = no collision up to the end of the search range.
    """

    @functools.cache
    def safe(t: float) -> bool:
        return not run_case(replace(case, detect_s=t)).collided

    lo, up = 0.0, hi
    if guess is not None:
        for t in (guess - 0.02, guess + 0.06):
            if lo < t < up:
                lo, up = (t, up) if safe(t) else (lo, t)
    if lo == 0.0 and not safe(0.0):
        return None, hi
    if up == hi and safe(hi):
        return hi, hi
    while up - lo > tol:
        mid = (lo + up) / 2
        lo, up = (mid, up) if safe(mid) else (lo, mid)
    return lo, hi
