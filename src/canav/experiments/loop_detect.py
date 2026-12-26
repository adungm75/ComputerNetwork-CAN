"""N3: which detector meets the AEB detection deadline, and at what false-alarm cost.

CLI: ``python -m canav.experiments.loop_detect --config config/experiments/N3_detector.yaml``

Detectors, all listening on the bus of the brake ECU:

- ``window``: :class:`canav.analysis.detector.Detector` (rules R1-R5) with window ``w`` and ``k``;
  the alarm is raised at the end of the window;
- ``frame``: the same rules R3-R5 checked per frame, without a window: unknown ID -> alarm; no
  frame of a periodic ID for 2.5 T -> alarm; ``m`` E2E errors among the last ``n`` frames of an
  ID -> alarm (``1/1`` = every error);
- ``binning``: Blevins et al. (AutoSec 2021), alarm when the last six frames of an ID arrived in
  less than ``alpha`` times its mean period (alpha = 3.5, their best F1). They label injected
  frames only, so missing frames are outside its design.

Closed loop: the attack run without reaction gives the alarm time of every detector (reaction
cannot change the past), then the run is repeated with that detection time.
"""

from __future__ import annotations

import argparse
import functools
import itertools
import json
import random
import sys
import time
from collections import deque
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from canav import e2e
from canav.analysis.detector import GAP_FACTOR, ONLINE_WARMUP_S, Detector
from canav.analysis.features import load_records, periodic_ids, window_features
from canav.experiments.closed_loop import Case, _network, run_case

WARMUP_NS = 1_000_000_000
MERGE_NS = 1_000_000_000  # alarms closer than 1 s count as one false alarm (chosen)


def records(frames, bus: str) -> pd.DataFrame:
    """Frames received on ``bus`` in the format of :func:`load_records`."""
    ok = sorted((f for f in frames if f.outcome == "ok" and f.bus == bus), key=lambda f: f.t_tx_end)
    return pd.DataFrame(
        {
            "t_ns": np.array([f.t_tx_end for f in ok], dtype=np.int64),
            "can_id": np.array([f.can_id for f in ok], dtype=np.int64),
            "ext": np.zeros(len(ok), dtype=bool),
            "data": [f.data for f in ok],
        }
    )


# ------------------------------------------------------------------- alarm times per detector
class FrameRules:
    """Per-frame rules, usable live: :meth:`frame` for every received frame, :meth:`overdue`
    for the instants at which a periodic ID became 2.5 periods late."""

    def __init__(self, db, periods: dict[int, float], m: int, n: int):
        self.known = {x.frame_id for x in db.messages}
        self.protected = {
            x.frame_id for x in db.messages if any(s.name == e2e.CRC_SIGNAL for s in x.signals)
        }
        self.limit = {c: round(GAP_FACTOR * t * 1e9) for c, t in periods.items()}
        self.m, self.n = m, n
        self.last: dict[int, int] = {}
        self.counter: dict[int, int] = {}
        self.hist: dict[int, deque] = {}

    def frame(self, t: int, cid: int, data: bytes) -> str | None:
        """Reason of the alarm raised by this frame, or None."""
        late = cid in self.last and cid in self.limit and t - self.last[cid] > self.limit[cid]
        self.last[cid] = t
        if cid not in self.known:
            return "unknown ID"
        if cid in self.protected:
            res = e2e.check(cid, data, self.counter.get(cid))
            if res.crc_ok:
                self.counter[cid] = res.counter
            h = self.hist.setdefault(cid, deque(maxlen=self.n))
            h.append(not res.ok)
            if not res.ok and sum(h) >= self.m:
                return "E2E errors"
        return "missing frames" if late else None

    def overdue(self, t: int) -> list[int]:
        """IDs whose last frame is more than 2.5 periods old at ``t``."""
        return [c for c, lim in self.limit.items() if c in self.last and t - self.last[c] > lim]


def frame_alarms(recs, db, periods: dict[int, float], m: int, n: int, t0: int, t1: int):
    """Alarm times of :class:`FrameRules` in ``[t0, t1)``; a gap alarms when it exceeds 2.5 T."""
    rules = FrameRules(db, periods, m, n)
    out = []
    t, ids = recs["t_ns"].to_numpy(np.int64), recs["can_id"].to_numpy(np.int64)
    for ti, cid, data in zip(t.tolist(), ids.tolist(), recs["data"], strict=True):
        reason = rules.frame(ti, cid, data)
        if reason and reason != "missing frames":
            out.append(ti)
    for cid, limit in rules.limit.items():
        tt = np.append(t[ids == cid], t1)
        gap = np.diff(tt) > limit
        out += (tt[:-1][gap] + limit).tolist()
    a = np.array(sorted(out), dtype=np.int64)
    return a[(a >= t0) & (a < t1)]


def binning_alarms(recs, mean_period: dict[int, float], alpha: float, t0: int, t1: int):
    out = []
    t, ids = recs["t_ns"].to_numpy(np.int64), recs["can_id"].to_numpy(np.int64)
    for cid, mu in mean_period.items():
        tt = t[ids == cid]
        span = tt[5:] - tt[:-5]
        out += tt[5:][span < alpha * mu * 1e9].tolist()
    a = np.array(sorted(out), dtype=np.int64)
    return a[(a >= t0) & (a < t1)]


class Bank:
    """All detectors of the experiment, fitted on normal traffic."""

    def __init__(self, cfg: dict, db, bitrate: int, train: list[pd.DataFrame], warmup_ns: int):
        self.cfg, self.db = cfg, db
        seen = set(train[0]["can_id"])  # with two buses only part of the IDs is on this bus
        self.periods = {c: t for c, t in periodic_ids(db).items() if c in seen}
        self.windows = {}
        for w in cfg["windows_s"]:
            feats = [
                window_features(
                    r,
                    db,
                    bitrate,
                    int(r["t_ns"].iloc[0]) + warmup_ns,
                    int(r["t_ns"].iloc[-1]),
                    window_s=w,
                    periods=self.periods,
                )
                for r in train
            ]
            det = Detector(self.periods, bitrate, window_s=w)
            self.windows[w] = det.fit(pd.concat(feats, ignore_index=True))
        self.mu = {
            c: float(np.mean([np.diff(r["t_ns"][r["can_id"] == c]).mean() for r in train])) / 1e9
            for c in self.periods
        }

    def alarms(self, recs: pd.DataFrame, t0: int, t1: int, seed: int) -> dict[tuple, np.ndarray]:
        out = {}
        phase = random.Random(seed).random()  # window grid not aligned with the traffic
        for w, det in self.windows.items():
            start = t0 + round(phase * w * 1e9)
            df = window_features(
                recs, self.db, det.bitrate, start, t1, window_s=w, periods=self.periods
            )
            ends = df["t_end_ns"].to_numpy(np.int64)
            for k in self.cfg["ks"]:
                out[("window", w, k)] = ends[det.rules(df, k)["alarm"].to_numpy()]
        for m, n in self.cfg["frame_m_of_n"]:
            out[("frame", 0.0, f"{m}/{n}")] = frame_alarms(
                recs, self.db, self.periods, m, n, t0, t1
            )
        a = float(self.cfg["binning_alpha"])
        out[("binning", 0.0, a)] = binning_alarms(recs, self.mu, a, t0, t1)
        return out


# ------------------------------------------------------------------------------------- jobs
def _clean(seed: int, v: float, duration: float, faults: tuple, network: dict) -> pd.DataFrame:
    case = Case(v, seed, network=network, obstacle=False, faults=faults)
    return records(run_case(case, duration).frames, _bus(network))


def _bus(network: dict) -> str:
    net, _ = _network(json.dumps(network, sort_keys=True))
    return next(m.bus for m in net.messages if "ThrottleBrakeActuator" in m.receivers)


@functools.lru_cache(maxsize=4)
def _bank(cfg_json: str, network_json: str) -> Bank:
    cfg, network = json.loads(cfg_json), json.loads(network_json)
    net, db = _network(json.dumps(network, sort_keys=True))
    tr = cfg["train"]
    recs = [
        _clean(s, tr["v_kmh"], tr["duration_s"], tuple(tr["faults"]), network) for s in tr["seeds"]
    ]
    return Bank(cfg, db, net.buses[_bus(network)], recs, WARMUP_NS)


def attack_job(args) -> list[dict]:
    cfg_json, network, attack, v, seed = args
    bank = _bank(cfg_json, json.dumps(network, sort_keys=True))
    spec, ref = {"type": attack}, None
    if attack == "flood_adas":  # flood on the ADAS bus: blocks ObjectList, not the chassis bus
        spec, ref = {"type": "flood", "bus": "adas"}, "obj"
    case = Case(v, seed, network=network, attack=spec, onset_ref=ref)
    r = run_case(case)
    alarms = bank.alarms(records(r.frames, _bus(network)), WARMUP_NS, r.t_end, seed)
    cache: dict[int | None, tuple] = {None: (r.collided, r.v_impact, r.gap_min)}
    rows = []
    for (kind, w, k), t in alarms.items():
        after = t[t > r.t_onset]
        det = int(after[0]) - r.t_onset if len(after) else None
        if det not in cache:
            x = run_case(replace(case, detect_s=det / 1e9))
            cache[det] = (x.collided, x.v_impact, x.gap_min)
        col, vi, gap = cache[det]
        rows.append(
            {
                "attack": attack,
                "v_kmh": v,
                "seed": seed,
                "detector": kind,
                "window_ms": w * 1e3,
                "param": k,
                "detect_ms": None if det is None else det / 1e6,
                "collided": col,
                "v_impact_kmh": vi * 3.6,
                "gap_m": max(gap, 0.0),
                "network": json.dumps(network, sort_keys=True),
            }
        )
    return rows


def _false_rows(source: str, alarms: dict[tuple, np.ndarray], duration_s: float) -> list[dict]:
    rows = []
    for (kind, w, k), t in alarms.items():
        n = 0 if len(t) == 0 else 1 + int((np.diff(t) > MERGE_NS).sum())
        rows.append(
            {
                "source": source,
                "detector": kind,
                "window_ms": w * 1e3,
                "param": k,
                "false_alarms": n,
                "raw_alarms": len(t),  # window rules: alarmed windows
                "duration_s": duration_s,
            }
        )
    return rows


def false_job(args) -> list[dict]:
    cfg_json, source, faults, v, duration, seed = args
    bank = _bank(cfg_json, "{}")
    recs = _clean(seed, v, duration, tuple(faults), {})
    t1 = round(duration * 1e9)
    return _false_rows(source, bank.alarms(recs, WARMUP_NS, t1, seed), duration - WARMUP_NS / 1e9)


def online_false_rows(cfg: dict) -> list[dict]:
    """vcan0 logs of the online tier (real scheduling jitter): trained on E0, false alarms
    counted before the anomaly of each E8 run and in runs of 10 min and 1 h without anomaly."""
    root = Path(cfg["online_root"])
    if not (root / "E0" / "can.log").exists():
        return []
    net, db = _network("{}")
    warm = round(ONLINE_WARMUP_S * 1e9)
    bank = Bank(cfg, db, net.buses["main"], [load_records(root / "E0" / "can.log")], warm)
    logs = [
        (run / "can.log", json.loads((run / "anomalies.json").read_text())[0]["start_ns"])
        for run in sorted(root.glob("E8_*"))
    ]
    for name in ("normal_600s", "normal_3600s"):  # normal traffic only
        if (root / name / "can.log").exists():
            logs.append((root / name / "can.log", None))
    rows = []
    for i, (log, t1) in enumerate(logs):
        recs = load_records(log)
        t0 = int(recs["t_ns"].iloc[0]) + warm
        # without an anomaly: stop 1 s before the end of the log (the ECUs shut down there)
        t1 = t1 or int(recs["t_ns"].iloc[-1]) - WARMUP_NS
        alarms = bank.alarms(recs[recs["t_ns"] < t1], t0, t1, i)
        rows += _false_rows("vcan0", alarms, (t1 - t0) / 1e9)
    return rows


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--config", required=True)
    p.add_argument("--out", default="results")
    p.add_argument("--jobs", type=int, default=6)
    p.add_argument("--part", nargs="+", default=["attacks", "false"])
    a = p.parse_args(argv)
    doc = yaml.safe_load(Path(a.config).read_text())
    cfg_json = json.dumps(doc["detectors"])
    out = Path(a.out) / doc["name"]
    out.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(a.jobs) as ex:
        if "attacks" in a.part:
            t0 = time.perf_counter()
            s = doc["attacks"]
            seeds = range(1, int(doc["seeds"]) + 1)
            todo = [
                (cfg_json, c["network"], *x)
                for c in s["cases"]
                for x in itertools.product(c["types"], s["v_kmh"], seeds)
            ]
            rows = list(itertools.chain.from_iterable(ex.map(attack_job, todo, chunksize=2)))
            pd.DataFrame(rows).to_csv(out / "attacks.csv", index=False)
            print(f"attacks: {len(rows)} rows, {time.perf_counter() - t0:.0f} s", flush=True)
        if "false" in a.part:
            t0 = time.perf_counter()
            s = doc["false_alarms"]
            todo = [
                (cfg_json, name, faults, s["v_kmh"], s["duration_s"], seed)
                for name, faults in s["sources"].items()
                for seed in s["seeds"]
            ]
            rows = list(itertools.chain.from_iterable(ex.map(false_job, todo)))
            rows += online_false_rows(doc["detectors"])
            pd.DataFrame(rows).to_csv(out / "false_alarms.csv", index=False)
            print(f"false: {len(rows)} rows, {time.perf_counter() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
