#!/usr/bin/env python3
"""CARLA demo: the closed loop of :mod:`canav.experiments.closed_loop` drives a CARLA car.

The bus is the SimPy model (arbitration), not vcan0: vcan0 has no arbitration, so a flood there
does not delay the AEB request. Same situation in three scenes:

  A  no attack: AEB stops the car in front of the broken-down car;
  B  flood just before AEB has to brake, nobody detects it: collision;
  C  same flood, the brake ECU detects it (per-frame rules) and brakes locally: no collision.

    scripts/start_carla.sh &                         # server, off screen
    python scripts/demo_carla.py                     # scenes A, B, C in a pygame window
    python scripts/demo_carla.py --no-window --scenes B --repeat 5
    python scripts/demo_carla.py --calibrate         # brake command -> deceleration

Every scene writes ``<out>/<scene><n>.json``; ``--record`` adds a GIF and a PNG per scene.
"""

from __future__ import annotations

import argparse
import json
import os
import queue
import sys
import time
from collections import deque
from pathlib import Path

import numpy as np
import yaml

from canav.analysis.features import periodic_ids
from canav.experiments.closed_loop import ClosedLoop
from canav.experiments.loop_detect import FrameRules
from canav.timing.budget import l_max
from canav.vehicle import Control, Route, VehicleState
from canav.vehicle.carla_bridge import CarlaBackend, to_xy

SCENARIO = Path("config/scenarios/carla_demo.yaml")
PARAMS = Path("config/online/ecu_params_carla.yaml")
VIEW, PANEL = (854, 480), 400
FLOOD = {"type": "flood"}  # ID 0x000 every 0.2 ms
ATTACK_TTC_S = 0.1  # the flood starts this long before the TTC threshold (chosen)
HOLD_S = 2.5  # the scene stays on screen after its end
TITLES = {
    "A": "Màn A: mạng bình thường",
    "B": "Màn B: tấn công flood, không phát hiện",
    "C": "Màn C: tấn công flood, có phát hiện",
}


class DemoBackend(CarlaBackend):
    """Ego on the straight, one stopped car, oncoming cars, people on the sidewalks."""

    def reset(self, scenario: dict) -> VehicleState:
        import carla

        sc = self.sc = scenario
        self.carla, self.dt = carla, float(sc["dt"])
        self.client = carla.Client(sc["host"], int(sc["port"]))
        self.client.set_timeout(float(sc["timeout"]))
        world = self.client.get_world()
        if not sc.get("map_loaded"):
            layers = sum(int(getattr(carla.MapLayer, n)) for n in sc["map_layers"])
            world = self.client.load_world(sc["map"], True, carla.MapLayer(layers))
        self.world = world
        self._orig_settings = world.get_settings()
        st = world.get_settings()
        st.synchronous_mode, st.fixed_delta_seconds = True, self.dt
        world.apply_settings(st)
        self._tm = self.client.get_trafficmanager(int(sc["tm_port"]))
        self._tm.set_synchronous_mode(True)
        self._tm.set_random_device_seed(int(sc["seed"]))
        cmap, bl = world.get_map(), world.get_blueprint_library()

        wp = cmap.get_waypoint(carla.Location(*sc["start"], 0.0))
        goal = carla.Location(*sc["goal"], 0.0)
        pts = [wp]
        while pts[-1].transform.location.distance(goal) > 2.0 and len(pts) < 400:
            pts.append(pts[-1].next(1.0)[0])
        self._route = Route([to_xy(p.transform.location.x, p.transform.location.y) for p in pts])
        self.goal, self.goal_radius = tuple(self._route.points[-1]), 2.0
        self._stops, self.visible_range = [], 60.0
        self.object_range = float(sc["object_range"])

        self.ego = self._spawn(bl.find(sc["ego_blueprint"]), pts[0].transform)
        self._set_brakes(float(sc["max_brake_torque"]), float(sc["engine_drag"]))
        self._ped = None
        self._hits: list[int] = []
        self._sensor = world.spawn_actor(
            bl.find("sensor.other.collision"), carla.Transform(), attach_to=self.ego
        )
        self._actor_ids.append(self._sensor.id)
        self._sensor.listen(self._on_collision)
        world.tick()
        self._measure_vehicle()
        self._others = []
        if sc.get("obstacle_s") is not None:
            self._add_traffic(sc, cmap, bl)
        for _ in range(15):
            world.tick()
        self._ids: dict[int, int] = {}
        if self._others:
            self._oid(self.obstacle.id)  # the stopped car is always object 1
        self.t0 = world.get_snapshot().timestamp.elapsed_seconds
        self.t, self.goal_reached = 0.0, False
        return self._state()

    def _spawn(self, bp, tf):
        tf = self.carla.Transform(tf.location, tf.rotation)
        tf.location.z += 0.4
        actor = self.world.spawn_actor(bp, tf)
        self._actor_ids.append(actor.id)
        return actor

    def _set_brakes(self, torque: float, engine_drag: float) -> None:
        pc = self.ego.get_physics_control()
        pc.damping_rate_zero_throttle_clutch_engaged = engine_drag
        wheels = pc.wheels
        for w in wheels:
            w.max_brake_torque = torque
        pc.wheels = wheels
        self.ego.apply_physics_control(pc)

    def _add_traffic(self, sc, cmap, bl) -> None:
        carla = self.carla
        bp = bl.find(sc["obstacle_blueprint"])
        half = 2.4  # refined below with the real bounding box
        x, y = self._route.point_at(sc["obstacle_s"] + half)
        tf = cmap.get_waypoint(carla.Location(*to_xy(x, y), 0.0)).transform
        car = self._spawn(bp, tf)
        car.apply_control(carla.VehicleControl(hand_brake=True))
        car.set_light_state(
            carla.VehicleLightState(
                carla.VehicleLightState.LeftBlinker | carla.VehicleLightState.RightBlinker
            )
        )
        self.obstacle = car
        self._others = [car]
        cars = [b for b in bl.filter("vehicle.*") if b.get_attribute("base_type") == "car"]
        for i, px in enumerate(sc["oncoming_x"]):
            wp = cmap.get_waypoint(carla.Location(px, sc["oncoming_y"], 0.0))
            npc = self._spawn(cars[(7 * i + 3) % len(cars)], wp.transform)
            npc.set_autopilot(True, self._tm.get_port())
            self._others.append(npc)
        walkers = list(bl.filter("walker.pedestrian.*"))
        for i, (px, py, d) in enumerate(sc["walkers"]):
            z = cmap.get_waypoint(carla.Location(px, py, 0.0)).transform.location.z
            tf = carla.Transform(
                carla.Location(px, py, z + 0.8), carla.Rotation(yaw=0.0 if d > 0 else 180.0)
            )
            w = self.world.try_spawn_actor(walkers[(5 * i + 2) % len(walkers)], tf)
            if w is None:
                print(f"walker {i} not spawned at {px}, {py}", file=sys.stderr)
                continue
            self._actor_ids.append(w.id)
            w.apply_control(
                carla.WalkerControl(carla.Vector3D(float(d), 0.0, 0.0), float(sc["walker_speed"]))
            )
            self._others.append(w)


# ------------------------------------------------------------------------------------ view
class View:
    """Chase camera + information panel (pygame)."""

    def __init__(self, window: bool):
        if not window:
            os.environ["SDL_VIDEODRIVER"] = "dummy"
        import pygame

        self.pg = pygame
        pygame.init()
        self.screen = pygame.display.set_mode((VIEW[0] + PANEL, VIEW[1]))
        pygame.display.set_caption("CAN + AEB")
        self.fonts = {n: pygame.font.SysFont("dejavusans", n) for n in (13, 16, 20, 44)}
        self.queue: queue.Queue = queue.Queue()

    def attach(self, backend: DemoBackend) -> None:
        carla = backend.carla
        bp = backend.world.get_blueprint_library().find("sensor.camera.rgb")
        bp.set_attribute("image_size_x", str(VIEW[0]))
        bp.set_attribute("image_size_y", str(VIEW[1]))
        tf = carla.Transform(carla.Location(x=-7.5, z=3.6), carla.Rotation(pitch=-12.0))
        self.queue = queue.Queue()
        self.camera = backend.world.spawn_actor(bp, tf, attach_to=backend.ego)
        backend._actor_ids.append(self.camera.id)
        self.camera.listen(self.queue.put)

    def detach(self) -> None:
        self.camera.stop()

    def image(self, frame: int):
        """Camera image of the world frame ``frame`` as a surface."""
        while True:
            img = self.queue.get(timeout=5.0)
            if img.frame >= frame:
                break
        a = np.frombuffer(img.raw_data, np.uint8).reshape(img.height, img.width, 4)
        return self.pg.surfarray.make_surface(a[:, :, 2::-1].swapaxes(0, 1))

    def text(self, s, x, y, size=16, color=(235, 235, 235)) -> None:
        self.screen.blit(self.fonts[size].render(s, True, color), (x, y))

    def bar(self, x, y, w, h, frac, color, frac2=0.0, color2=None) -> None:
        pg = self.pg
        pg.draw.rect(self.screen, (60, 60, 60), (x, y, w, h))
        n = round(w * min(frac, 1.0))
        pg.draw.rect(self.screen, color, (x, y, n, h))
        if color2:
            pg.draw.rect(self.screen, color2, (x + n, y, round(w * min(frac2, 1.0 - frac)), h))

    def draw(self, img, h: dict) -> None:
        pg, x = self.pg, VIEW[0] + 16
        blue, red, green, amber = (57, 135, 229), (208, 59, 59), (12, 163, 12), (250, 178, 25)
        grey = (170, 170, 170)
        self.screen.fill((26, 26, 25))
        self.screen.blit(img, (0, 0))
        self.text(h["title"], x, 12, 16)
        self.text(f"{h['v'] * 3.6:.0f}", x, 38, 44)
        self.text("km/h", x + 66, 66, 16, grey)
        gap = "-" if h["gap"] is None else f"{h['gap']:.1f} m"
        ttc = "-" if h["ttc"] is None else f"{h['ttc']:.2f} s"
        self.text(f"khoảng cách  {gap}", x + 150, 46, 16)
        self.text(f"TTC  {ttc}   (AEB < 1.50 s)", x + 150, 70, 16)
        self.text("Tải bus CAN (100 ms gần nhất)", x, 108, 13, grey)
        self.bar(x, 128, PANEL - 32, 16, h["load"], blue, h["load_attack"], red)
        self.text(f"ECU {h['load'] * 100:.0f} %", x, 148, 13, blue)
        self.text(f"kẻ tấn công {h['load_attack'] * 100:.0f} %", x + 90, 148, 13, red)
        self.text("Frame trên bus (20 ms gần nhất)", x, 176, 13, grey)
        w = PANEL - 32
        pg.draw.rect(self.screen, (45, 45, 45), (x, 196, w, 26))
        for start, end, kind in h["strip"]:
            c = {"attack": red, "aeb": amber}.get(kind, blue)
            pg.draw.rect(
                self.screen, c, (x + round(start * w), 196, max(1, int((end - start) * w)), 26)
            )
        self.text("xanh: ECU   vàng: lệnh AEB   đỏ: tấn công", x, 226, 13, grey)
        rows = [
            ("Lệnh AEB tới phanh", h["aeb_txt"], h["aeb_color"]),
            ("Bộ phát hiện", h["det_txt"], h["det_color"]),
            ("Phanh đang áp dụng", f"{h['decel_cmd']:.1f} m/s²", (235, 235, 235)),
        ]
        for i, (a, b, c) in enumerate(rows):
            col = {"g": green, "r": red, "a": amber}.get(c, c if isinstance(c, tuple) else grey)
            self.text(a, x, 258 + 26 * i, 13, grey)
            self.text(b, x + 160, 256 + 26 * i, 16, col)
        if h["deadline"] is not None:
            left = max(0.0, 1 - h["since"] / h["deadline"]) if h["running"] else 0.0
            self.text(
                f"Thời hạn phát hiện {h['deadline'] * 1e3:.0f} ms, đã qua "
                f"{h['since'] * 1e3:.0f} ms",
                x,
                344,
                13,
                grey,
            )
            self.bar(x, 364, w, 14, left, amber if left > 0 else red)
        if h["result"]:
            txt, ok = h["result"]
            self.text(txt, x, 400, 20, green if ok else red)
            self.text(h["result2"], x, 430, 13)
        pg.display.flip()

    def grab(self):
        from PIL import Image

        a = self.pg.surfarray.array3d(self.screen).swapaxes(0, 1)
        return Image.fromarray(a)

    def closed(self) -> bool:
        return any(e.type == self.pg.QUIT for e in self.pg.event.get())


# ----------------------------------------------------------------------------------- scene
def run_scene(scene: str, sc: dict, params: dict, view: View | None, record: bool, pace: bool):
    dt, v0 = float(sc["dt"]), sc["v_kmh"] / 3.6
    ttc_thr, decel = float(params["AEB"]["ttc_threshold"]), float(params["AEB"]["decel_req"])
    backend = DemoBackend(sc)
    images, wall = [], []
    try:
        if view:
            view.attach(backend)
        state = backend._state()
        attack = FLOOD if scene in "BC" else None
        loop = ClosedLoop({}, backend, state, params, int(sc["seed"]), attack)
        rules = FrameRules(loop.db, periodic_ids(loop.db), 2, 6)
        brake_ecu = loop.ecus["ThrottleBrakeActuator"]
        aeb_id = loop.db.get_message_by_name("AEB_BrakeRequest").frame_id
        t_onset = t_detect = reason = None
        recent, last_aeb, deadline = deque(), 0, None
        aeb_active = False

        def on_frame(f) -> None:  # live detector + statistics on the brake ECU's bus
            nonlocal t_detect, reason, last_aeb, aeb_active
            recent.append(f)
            if f.can_id == aeb_id:
                last_aeb = f.t_tx_end
                aeb_active = bool(loop.db.decode_message(aeb_id, f.data)["active"])
            why = rules.frame(f.t_tx_end, f.can_id, f.data)
            if scene == "C" and why and t_detect is None and t_onset is not None:
                t_detect, reason = loop.env.now, why
                loop.react(decel)

        next(iter(loop.buses.values())).listeners.append(on_frame)
        end = None
        result = result2 = None
        v_cruise = v_hit = 0.0
        gap = ttc = None
        deadline_t = time.perf_counter()
        n_hold = round(HOLD_S / dt)
        v_prev = 0.0
        while n_hold > 0 and loop.env.now < 60e9:
            t_wall = time.perf_counter()
            if end is None:
                st = loop.step()
            else:  # scene over: keep the car braked, the world moving
                st = backend.step(Control(brake=1.0))
                n_hold -= 1
            now = loop.env.now
            o = next((x for x in st.objects if x["id"] == 1), None)
            if o:
                gap = max(0.0, _gap(backend, o))
                ttc = gap / st.speed if st.speed > 0.5 else None
            if end is None:
                v_cruise = max(v_cruise, st.speed)
                if attack and t_onset is None and ttc and ttc < ttc_thr + ATTACK_TTC_S:
                    t_onset, loop.onset_ns = now, now
                    deadline = ttc - st.speed / (2 * decel)
                    loop._build_attacker()
                if st.collisions:
                    v_hit, end = v_prev, now
                    result = f"VA CHẠM ở {v_hit * 3.6:.0f} km/h", False
                elif o and v_cruise > 5 and st.speed < 0.3:
                    end = now
                    result = f"DỪNG KỊP, còn {gap:.1f} m", True
                if end is not None:
                    if t_detect:
                        result2 = f"phát hiện sau {(t_detect - t_onset) / 1e6:.2f} ms ({reason})"
                    elif t_onset:
                        result2 = "không phát hiện, chỉ có phanh nhẹ của watchdog"
                    else:
                        result2 = "AEB dừng xe qua bus CAN bình thường"
            v_prev = st.speed
            if view:
                while recent and recent[0].t_tx_end < now - 100_000_000:
                    recent.popleft()
                view.draw(
                    view.image(backend.world.get_snapshot().frame),
                    _hud(
                        scene,
                        st,
                        gap,
                        ttc,
                        recent,
                        now,
                        aeb_active,
                        now - last_aeb,
                        t_onset,
                        t_detect,
                        reason,
                        deadline,
                        end,
                        result,
                        result2,
                        brake_ecu,
                        loop,
                    ),
                )
                if record and len(wall) % 3 == 0:
                    images.append(view.grab())
                if view.closed():
                    raise KeyboardInterrupt
            wall.append(time.perf_counter() - t_wall)
            if pace:
                deadline_t = max(deadline_t + dt, time.perf_counter() - dt)
                time.sleep(max(0.0, deadline_t - time.perf_counter()))
        if view:
            view.detach()
        w = np.array(wall)
        rec = {
            "scene": scene,
            "ok": result is not None and result[1] == (scene != "B"),
            "collided": result is not None and not result[1],
            "v_cruise_kmh": v_cruise * 3.6,
            "v_impact_kmh": v_hit * 3.6,
            "gap_m": gap,
            "deadline_ms": deadline and deadline * 1e3,
            "l_max_ms": l_max(v0, ttc_thr, decel) * 1e3,
            "detect_ms": t_detect and (t_detect - t_onset) / 1e6,
            "reason": reason,
            "frames_per_s": float(1 / w.mean()),
            "frame_ms_p95": float(np.percentile(w, 95) * 1e3),
        }
        return rec, images
    finally:
        backend.close()


def _gap(backend, o) -> float:
    s, _ = backend._route.project(o["x"], o["y"])
    return s - o["length"] / 2 - backend._front_s


def _hud(
    scene,
    st,
    gap,
    ttc,
    recent,
    now,
    aeb_active,
    aeb_age,
    t_onset,
    t_detect,
    reason,
    deadline,
    end,
    result,
    result2,
    brake_ecu,
    loop,
) -> dict:
    bits = {True: 0, False: 0}
    strip = []
    for f in recent:
        bits[f.label is not None] += f.bits
        t0 = 1 - (now - f.t_tx_start) / 20e6
        if t0 >= 0:
            kind = "attack" if f.label else "aeb" if f.name == "AEB_BrakeRequest" else "ecu"
            strip.append((t0, 1 - (now - f.t_tx_end) / 20e6, kind))
    cap = 0.1 * loop.net.buses["main"]
    if aeb_age > 30_000_000 and now > 1e9:
        aeb = f"MẤT ({aeb_age / 1e6:.0f} ms)", "r"
    elif aeb_active:
        aeb = "PHANH KHẨN CẤP", "a"
    else:
        aeb = "bình thường", "g"
    if t_detect:
        det = f"TẤN CÔNG ({reason})", "a"
    else:
        det = ("tắt", "") if scene == "B" else ("bình thường", "g")
    ref = (t_detect or end or now) if t_onset else now
    return {
        "title": TITLES[scene],
        "v": st.speed,
        "gap": gap,
        "ttc": ttc,
        "load": bits[False] / cap,
        "load_attack": bits[True] / cap,
        "strip": strip,
        "aeb_txt": aeb[0],
        "aeb_color": aeb[1],
        "det_txt": det[0],
        "det_color": det[1],
        "decel_cmd": loop.ctrl.control.brake * brake_ecu.veh["b_max"],
        "deadline": deadline,
        "since": 0.0 if t_onset is None else (ref - t_onset) / 1e9,
        "running": True,
        "result": result,
        "result2": result2,
    }


# ------------------------------------------------------------------------------ calibration
def calibrate(sc: dict) -> None:
    """Deceleration from 50 km/h for several brake commands (one spawn per value)."""
    for b in (0.0, 0.2, 0.75, 1.0):
        backend = DemoBackend(sc | {"obstacle_s": None})
        try:
            st = backend._state()
            while st.speed < 14.0 and st.t_sim < 15:  # really drive: gear and engine matter
                st = backend.step(Control(throttle=1.0))
            v = [st.speed]
            while v[-1] > 0.3 and len(v) < 150:
                v.append(backend.step(Control(brake=b)).speed)
            v = np.array(v)
            dist = float(np.sum(v[1:]) * backend.dt)
            decel = (v[0] ** 2 - v[-1] ** 2) / (2 * dist)
            print(
                f"brake {b:.2f}: {v[0] * 3.6:.1f} -> {v[-1] * 3.6:.1f} km/h in {dist:.1f} m, "
                f"mean decel {decel:.2f} m/s^2",
                flush=True,
            )
        finally:
            backend.close()
        sc = sc | {"map_loaded": True}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--scenes", default="ABC")
    p.add_argument("--repeat", type=int, default=1, help="runs per scene (seed + 0, 1, ...)")
    p.add_argument("--scenario", default=str(SCENARIO))
    p.add_argument("--speed", type=float, default=None, help="cruise speed [km/h]")
    p.add_argument("--no-window", action="store_true", help="draw off screen")
    p.add_argument("--no-camera", action="store_true", help="no images at all")
    p.add_argument("--fast", action="store_true", help="do not pace to real time")
    p.add_argument("--record", action="store_true", help="GIF + PNG per scene")
    p.add_argument("--calibrate", action="store_true")
    p.add_argument("--out", default="results/carla_demo")
    a = p.parse_args(argv)
    sc = yaml.safe_load(Path(a.scenario).read_text())
    if a.speed:
        sc["v_kmh"] = a.speed
    if a.calibrate:
        calibrate(sc)
        return 0
    params = yaml.safe_load(PARAMS.read_text())
    params["vehicle"]["b_max"] = float(sc["b_max"])
    # AEB is the last layer: Planning does not react to objects (as in closed_loop)
    params["Planning"] |= {
        "v_cruise": sc["v_kmh"] / 3.6,
        "path_half_width": 0.0,
        "pass_distance": 0.0,
        "lookahead": [5.0, 10.0, 15.0],
    }
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    view = None if a.no_camera else View(not a.no_window)
    good = 0
    runs = [(s, i) for i in range(a.repeat) for s in a.scenes]
    for n, (scene, i) in enumerate(runs):
        cfg = sc | {"seed": int(sc["seed"]) + i, "map_loaded": n > 0}
        rec, images = run_scene(scene, cfg, params, view, a.record, not a.fast)
        rec["seed"] = cfg["seed"]
        good += rec["ok"]
        name = f"{scene}{i + 1}"
        (out / f"{name}.json").write_text(json.dumps(rec, indent=2))
        print(json.dumps(rec), flush=True)
        if images:
            images[-1].save(out / f"{name}.png")
            small = [im.resize((im.width * 5 // 8, im.height * 5 // 8)) for im in images]
            ms = round(3000 * cfg["dt"])
            small[0].save(
                out / f"{name}.gif", save_all=True, append_images=small[1:], duration=ms, loop=0
            )
    print(f"{good}/{len(runs)} scenes as scripted -> {out}")
    return 0 if good == len(runs) else 1


if __name__ == "__main__":
    sys.exit(main())
