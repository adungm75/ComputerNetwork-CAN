"""The timing rules on real-vehicle traffic: the ROAD dataset (Verma et al., PLOS ONE 2024).

CLI: ``python -m canav.experiments.road --data ../data/road``

ROAD ships signals reverse-engineered with CAN-D, but no specification of periods, alive counters
or checksums, so only the rules that need timing and identifiers can run: unknown ID, missing frame
(no frame of a periodic ID for ``g`` mean periods) and Binning (Blevins et al. 2021). Mean periods
and known IDs come from one ambient capture (:data:`TRAIN`); the other ambient captures give false
alarms, the attack captures detections.

- An ID is monitored by a rule if its mean period is at most 100 ms (chosen: the range of control
  and sensor messages) and it never broke that rule in the training capture.
- ID 0xFFF is ignored: the authors put it in place of constant, aperiodic and rare IDs (their
  Section 4.2). They could have raised unknown-ID alarms: that false-alarm rate is optimistic.
- An alarm episode merges alarms closer than 1 s, as in N3.
- Detection time: from the first injected frame (ID and payload pattern of the metadata; for
  fuzzing the first unknown ID or ``FF..`` payload inside the interval) to the first alarm that
  concerns the injected ID, or an unknown ID.

Writes ``report/tables/ROAD_{ids,ambient,attacks}.csv``.
"""

from __future__ import annotations

import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from canav.experiments.loop_detect import MERGE_NS

TRAIN = "ambient_dyno_drive_basic_long"
FACTORS = (1.5, 2.5, 4.5)
MAX_PERIOD_S = 0.1
MIN_FRAMES = 100
ALPHA = 3.5
FILLER = 0xFFF


def load(path: Path, data: bool = False) -> tuple[np.ndarray, np.ndarray, np.ndarray | None]:
    """(time [ns], ID, payload hex) of a candump log; payloads only on request (memory)."""
    ts, ids, pay = [], [], []
    for c in pd.read_csv(path, sep=" ", header=None, usecols=[0, 2], chunksize=500_000, dtype=str):
        t = c[0].str.strip("()").str.replace(".", "", regex=False).astype(np.int64)  # [us]
        f = c[2].str.split("#", n=1, expand=True)
        ts.append(t.to_numpy() * 1000)
        ids.append(np.array([int(x, 16) for x in f[0]], dtype=np.int64))
        if data:
            pay.append(f[1].to_numpy())
    return np.concatenate(ts), np.concatenate(ids), np.concatenate(pay) if data else None


def train(t: np.ndarray, ids: np.ndarray) -> pd.DataFrame:
    rows = []
    for cid in np.setdiff1d(ids, [FILLER]):
        d = np.diff(t[ids == cid])
        if len(d) >= MIN_FRAMES:
            six = np.convolve(d, np.ones(5, np.int64), "valid").min()  # shortest span of 6 frames
            rows.append((cid, d.mean() / 1e9, d.max() / d.mean(), six / d.mean()))
        else:
            rows.append((cid, np.nan, np.nan, np.nan))
    return pd.DataFrame(rows, columns=["can_id", "mean_s", "max_gap_ratio", "min_span_ratio"])


def gap_alarms(t, ids, model: pd.DataFrame, g: float) -> tuple[np.ndarray, np.ndarray]:
    """(alarm times, IDs) of the missing-frame rule."""
    out_t, out_i = [], []
    m = model[(model["mean_s"] <= MAX_PERIOD_S) & (model["max_gap_ratio"] <= g)]
    for cid, mean in zip(m["can_id"], m["mean_s"], strict=True):
        tt = np.append(t[ids == cid], t[-1])
        limit = round(g * mean * 1e9)
        late = np.diff(tt) > limit
        out_t.append(tt[:-1][late] + limit)
        out_i.append(np.full(late.sum(), cid))
    return np.concatenate(out_t), np.concatenate(out_i)


def binning(t, ids, model: pd.DataFrame) -> tuple[np.ndarray, np.ndarray]:
    out_t, out_i = [], []
    m = model[(model["mean_s"] <= MAX_PERIOD_S) & (model["min_span_ratio"] >= ALPHA)]
    for cid, mean in zip(m["can_id"], m["mean_s"], strict=True):
        tt = t[ids == cid]
        if len(tt) > 5:
            hit = tt[5:] - tt[:-5] < ALPHA * mean * 1e9
            out_t.append(tt[5:][hit])
            out_i.append(np.full(hit.sum(), cid))
    return np.concatenate(out_t), np.concatenate(out_i)


def alarms(t, ids, model) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    new = ~np.isin(ids, [*model["can_id"], FILLER])
    out = {"unknown ID": (t[new], ids[new])}
    out |= {f"missing frame, g={g}": gap_alarms(t, ids, model, g) for g in FACTORS}
    out["Binning"] = binning(t, ids, model)
    return out


def episodes(t: np.ndarray) -> int:
    t = np.sort(t)
    return 0 if len(t) == 0 else 1 + int((np.diff(t) > MERGE_NS).sum())


def _ids_per_episode(t: np.ndarray, ids: np.ndarray) -> float | None:
    if len(t) == 0:
        return None
    k = np.argsort(t)
    parts = np.split(ids[k], np.flatnonzero(np.diff(t[k]) > MERGE_NS) + 1)
    return float(np.median([len(np.unique(x)) for x in parts]))


def ambient_job(args) -> list[dict]:
    path, model = args
    t, ids, _ = load(path)
    return [
        {
            "capture": path.stem,
            "rule": rule,
            "duration_s": (t[-1] - t[0]) / 1e9,
            "episodes": episodes(a),
            "alarms": len(a),
            "ids": len(np.unique(i)),
            # IDs that alarm in one episode: a pause of one ECU or of a large part of the bus?
            "ids_per_episode": _ids_per_episode(a, i),
        }
        for rule, (a, i) in alarms(t, ids, model).items()
    ]


def _match(payload: np.ndarray, pattern: str) -> np.ndarray:
    fixed = [(k, c) for k, c in enumerate(pattern.upper()) if c != "X"]
    return np.array(
        [len(p) == len(pattern) and all(p[k].upper() == c for k, c in fixed) for p in payload]
    )


def attack_job(args) -> list[dict]:
    path, meta, model = args
    t, ids, pay = load(path, data=True)
    lo, hi = (t[0] + round(x * 1e9) for x in meta["injection_interval"])
    inside = (t >= lo - 50_000_000) & (t <= hi + 50_000_000)  # rounding of the metadata
    fuzz = meta["injection_id"] == "XXX"
    if fuzz:
        hit = inside & _match(pay, meta["injection_data_str"])
    else:
        cid = int(meta["injection_id"], 16)
        hit = inside & (ids == cid) & _match(pay, meta["injection_data_str"])
    t0, t1 = t[hit][0], t[hit][-1]
    rows = []
    for rule, (a, i) in alarms(t, ids, model).items():
        rel = (a >= t0) & (a <= t1)
        if not fuzz and rule != "unknown ID":
            rel &= i == cid
        rows.append(
            {
                "capture": path.stem,
                "kind": "fuzzing" if fuzz else "masquerade" if meta["modified"] else "fabrication",
                "rule": rule,
                "detected": bool(rel.any()),
                "detect_ms": (a[rel].min() - t0) / 1e6 if rel.any() else None,
                "injected": int(hit.sum()),
                "episodes_before": episodes(a[a < t0]),
                "before_s": (t0 - t[0]) / 1e9,
            }
        )
    return rows


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--data", default="../data/road")
    p.add_argument("--tables", default="report/tables")
    p.add_argument("--jobs", type=int, default=3)  # the longest capture needs about 1 GB
    a = p.parse_args(argv)
    root, tab = Path(a.data), Path(a.tables)
    model = train(*load(root / "ambient" / f"{TRAIN}.log")[:2])
    fast = model["mean_s"] <= MAX_PERIOD_S
    rows = [{"set": "IDs in the training capture", "ids": len(model)}]
    rows.append({"set": "mean period <= 100 ms", "ids": int(fast.sum())})
    for g in FACTORS:
        n = int((fast & (model["max_gap_ratio"] <= g)).sum())
        rows.append({"set": f"monitored, g={g}", "ids": n})
    n = int((fast & (model["min_span_ratio"] >= ALPHA)).sum())
    rows.append({"set": "monitored, Binning", "ids": n})
    pd.DataFrame(rows).to_csv(tab / "ROAD_ids.csv", index=False)

    logs = sorted((root / "ambient").glob("*.log"), key=lambda x: -x.stat().st_size)
    meta = json.loads((root / "attacks" / "capture_metadata.json").read_text())
    todo = [
        (root / "attacks" / f"{k}.log", v, model)
        for k, v in meta.items()
        if v["injection_interval"]
    ]
    with ProcessPoolExecutor(a.jobs) as ex:
        amb = pd.DataFrame(
            sum(ex.map(ambient_job, [(x, model) for x in logs if x.stem != TRAIN]), [])
        )
        att = pd.DataFrame(sum(ex.map(attack_job, todo), []))
    amb.round(3).to_csv(tab / "ROAD_ambient.csv", index=False)
    att.round(3).to_csv(tab / "ROAD_attacks.csv", index=False)
    print(pd.DataFrame(rows).to_string(index=False))
    g = amb.groupby("rule", sort=False)[["duration_s", "episodes", "alarms"]].sum()
    g["per_hour"] = g["episodes"] / g["duration_s"] * 3600
    print(g.round(2).to_string())
    g = att.groupby(["kind", "rule"], sort=False)
    print(
        g.agg(
            n=("detected", "size"), detected=("detected", "sum"),
            median_ms=("detect_ms", "median"), max_ms=("detect_ms", "max"),
        ).round(2).to_string()
    )  # fmt: skip
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
