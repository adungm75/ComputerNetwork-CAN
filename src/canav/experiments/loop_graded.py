"""N5: graded braking. Does a mild first reaction keep the cars apart and soften false alarms?

CLI: ``python -m canav.experiments.loop_graded --config config/experiments/N5_graded.yaml``

The per-frame rules of N3 run at up to three strictness levels (:data:`LEVELS` in the YAML:
``m/n`` E2E errors, a gap of ``gap`` periods). A policy maps levels to a deceleration; the
strongest active one is applied at the brake ECU. A level stays active while a periodic frame is
overdue and for ``hold_s`` after its last trigger, then the brake is released.

The rules listen to the bus only and the ECU cycles do not depend on the vehicle, so the alarm
times of the run without reaction are the alarm times of the run with reaction (as in N3).

- attacks: collisions and impact speed per policy;
- false alarms: 30 s runs with random frame loss and no obstacle: braking episodes, time under
  braking and speed lost;
- the recorded vcan0 logs: episodes of each level per hour.
"""

from __future__ import annotations

import argparse
import itertools
import json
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
from canav.analysis.detector import ONLINE_WARMUP_S
from canav.analysis.features import load_records, periodic_ids
from canav.experiments.closed_loop import Case, _network, run_case
from canav.experiments.loop_detect import WARMUP_NS, _bus, records


def active_intervals(
    recs, db, periods: dict[int, float], m: int, n: int, gap: float, hold: int, t0: int, t1: int
) -> list[tuple[int, int]]:
    """Merged ``[start, end)`` in which one level is active, clipped to ``[t0, t1)``."""
    known = {x.frame_id for x in db.messages}
    protected = {
        x.frame_id for x in db.messages if any(s.name == e2e.CRC_SIGNAL for s in x.signals)
    }
    t, ids = recs["t_ns"].to_numpy(np.int64), recs["can_id"].to_numpy(np.int64)
    out: list[tuple[int, int]] = []
    counter: dict[int, int] = {}
    hist: dict[int, deque] = {}
    for ti, cid, data in zip(t.tolist(), ids.tolist(), recs["data"], strict=True):
        if cid not in known:
            out.append((ti, ti + hold))
        elif cid in protected:
            res = e2e.check(cid, data, counter.get(cid))
            if res.crc_ok:
                counter[cid] = res.counter
            h = hist.setdefault(cid, deque(maxlen=n))
            h.append(not res.ok)
            if not res.ok and sum(h) >= m:
                out.append((ti, ti + hold))
    for cid, period in periods.items():
        limit = round(gap * period * 1e9)
        tt = np.append(t[ids == cid], t1)
        late = np.diff(tt) > limit
        out += zip((tt[:-1][late] + limit).tolist(), (tt[1:][late] + hold).tolist(), strict=True)
    merged: list[list[int]] = []
    for a, b in sorted((max(a, t0), min(b, t1)) for a, b in out if b > t0 and a < t1):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return [(a, b) for a, b in merged]


def plan(intervals: dict[str, list[tuple[int, int]]], policy: dict[str, float]) -> tuple:
    """Deceleration steps ``((t_ns, decel), ...)`` of the strongest active level."""
    edges = sorted({x for lv in policy for iv in intervals[lv] for x in iv})
    out: list[tuple[int, float]] = []
    for t in edges:
        a = max((d for lv, d in policy.items() if any(s <= t < e for s, e in intervals[lv])),
                default=0.0)  # fmt: skip
        if not out or out[-1][1] != a:
            out.append((t, a))
    return tuple(out)


def _levels(cfg: dict, recs, db, periods, t0: int, t1: int) -> dict[str, list[tuple[int, int]]]:
    hold = round(cfg["hold_s"] * 1e9)
    return {
        name: active_intervals(recs, db, periods, *lv["errors"], lv["gap"], hold, t0, t1)
        for name, lv in cfg["levels"].items()
    }


def attack_job(args) -> list[dict]:
    cfg, attack, v, seed = args
    _, db = _network("{}")
    case = Case(v, seed, attack={"type": attack})
    r = run_case(case)
    # the reacting car needs longer to stop than the undetected one to crash: the attack goes
    # on, so the last state of every level is kept after the end of the first run
    lv = _levels(cfg, records(r.frames, _bus({})), db, periodic_ids(db), WARMUP_NS, r.t_end)
    end = 1 << 62
    lv = {k: [(a, end if b >= r.t_end else b) for a, b in iv] for k, iv in lv.items()}
    rows = []
    for name, policy in cfg["policies"].items():
        steps = tuple(s for s in plan(lv, policy) if s[0] < end)
        x = run_case(replace(case, plan=steps)) if steps else r
        rows.append(
            {
                "policy": name,
                "attack": attack,
                "v_kmh": v,
                "seed": seed,
                "first_ms": (steps[0][0] - r.t_onset) / 1e6 if steps else None,
                "collided": x.collided,
                "v_impact_kmh": x.v_impact * 3.6,
                "gap_m": max(x.gap_min, 0.0),
            }
        )
    return rows


def false_job(args) -> list[dict]:
    cfg, loss, v, duration, seed = args
    _, db = _network("{}")
    case = Case(v, seed, obstacle=False, faults=({"drop_prob": loss},))
    r = run_case(case, duration)
    lv = _levels(cfg, records(r.frames, _bus({})), db, periodic_ids(db), WARMUP_NS, r.t_end)
    ref = np.array(r.speed)
    rows = []
    for name, policy in cfg["policies"].items():
        steps = plan(lv, policy)
        x = np.array(run_case(replace(case, plan=steps), duration).speed) if steps else ref
        t = np.array([s[0] for s in steps] + [r.t_end], dtype=np.int64)
        a = np.array([s[1] for s in steps])
        rows.append(
            {
                "policy": name,
                "loss": loss,
                "seed": seed,
                "duration_s": (r.t_end - WARMUP_NS) / 1e9,
                "episodes": int(((a > 0) & (np.append(0, a[:-1]) == 0)).sum()) if len(a) else 0,
                "full_episodes": int((a >= cfg["full_decel"]).sum()),
                "braking_s": float((np.diff(t) * (a > 0)).sum() / 1e9),
                "speed_drop_max_kmh": float((ref - x).max() * 3.6),
                "distance_lost_m": float((ref - x).sum() * (r.t_end / 1e9) / len(ref)),
            }
        )
    return rows


def online_job(args) -> list[dict]:
    cfg, log = args
    _, db = _network("{}")
    recs = load_records(log)
    t0 = int(recs["t_ns"].iloc[0]) + round(ONLINE_WARMUP_S * 1e9)
    t1 = int(recs["t_ns"].iloc[-1]) - WARMUP_NS
    lv = _levels(cfg, recs, db, periodic_ids(db), t0, t1)
    base = {"log": Path(log).parent.name, "duration_s": (t1 - t0) / 1e9}
    return [base | {"level": k, "episodes": len(iv)} for k, iv in lv.items()]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--config", required=True)
    p.add_argument("--out", default="results")
    p.add_argument("--jobs", type=int, default=6)
    a = p.parse_args(argv)
    doc = yaml.safe_load(Path(a.config).read_text())
    cfg = doc["reaction"]
    out = Path(a.out) / doc["name"]
    out.mkdir(parents=True, exist_ok=True)
    s, f = doc["attacks"], doc["false_alarms"]
    seeds = range(1, int(doc["seeds"]) + 1)
    attacks = [(cfg, *x) for x in itertools.product(s["types"], s["v_kmh"], seeds)]
    lossy = [(cfg, loss, f["v_kmh"], f["duration_s"], x) for loss in f["loss"] for x in f["seeds"]]
    logs = [(cfg, x) for x in f["online_logs"] if Path(x).exists()]
    with ProcessPoolExecutor(a.jobs) as ex:
        for name, fn, todo in (
            ("attacks", attack_job, attacks),
            ("false_alarms", false_job, lossy),
            ("online", online_job, logs),
        ):
            t0 = time.perf_counter()
            rows = list(itertools.chain.from_iterable(ex.map(fn, todo)))
            pd.DataFrame(rows).to_csv(out / f"{name}.csv", index=False)
            print(f"{name}: {len(rows)} rows, {time.perf_counter() - t0:.0f} s", flush=True)
    (out / "config.json").write_text(json.dumps(doc, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
