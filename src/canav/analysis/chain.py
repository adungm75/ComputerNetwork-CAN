"""End-to-end latency of the AEB chain with lost frames, after Günzel et al. (ACM TECS 2023).

Chain: Perception samples (release of ObjectList_0, which carries the nearest object) -> bus ->
AEB cycle -> bus -> AEB_BrakeRequest received by the brake ECU.

- **reaction time**: an event happens right after a sample; it is seen by the next sample whose
  frame is delivered, read by the next AEB cycle, and acts when the next AEB_BrakeRequest is
  delivered. Measured from the *previous* sample instant, i.e. the latest instant at which the
  event could have been missed (their augmented immediate forward chain).
- **data age**: from the sample used by a delivered AEB_BrakeRequest until the brake ECU receives
  the next one that replaces it.

``metrics.json`` reports another number (``e2e``): the delivery time minus the *freshest* input of
the frames that arrived. It never sees a sample whose frame was lost.

CLI: ``python -m canav.analysis.chain`` -> ``report/tables/E7_chain.csv``
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from canav.experiments.run import build_network, expand, load_doc, resolve
from canav.experiments.sim import SimConfig, run_sim

SENSE, REQUEST = "ObjectList_0", "AEB_BrakeRequest"
CONFIGS = ("E0_baseline", "E7_drop", "E7_delay")


def chain_latency(frames) -> tuple[np.ndarray, np.ndarray]:
    """(reaction times, data ages) in ns; the last samples without an outcome are left out."""
    sense = sorted((f for f in frames if f.name == SENSE), key=lambda f: f.t_release)
    sample = np.array([f.t_release for f in sense], dtype=np.int64)
    got = [f for f in sense if f.outcome == "ok"]
    seen_t = np.array([f.t_tx_end for f in got], dtype=np.int64)  # delivery to the AEB ECU
    seen_s = np.array([f.t_release for f in got], dtype=np.int64)  # sample it carries
    req = sorted(
        (f for f in frames if f.name == REQUEST and f.outcome == "ok"), key=lambda f: f.t_tx_end
    )
    read = np.array([f.t_release for f in req], dtype=np.int64)  # AEB cycle start: inputs read
    act = np.array([f.t_tx_end for f in req], dtype=np.int64)

    used = np.searchsorted(seen_t, read, side="right") - 1  # latest sample known to each cycle
    ok = used >= 0
    origin = seen_s[used[ok]]
    act = act[ok]
    k = np.searchsorted(origin, sample[1:], side="left")  # first request built on sample >= k
    hit = k < len(act)
    reaction = act[k[hit]] - sample[:-1][hit]
    age = act[1:] - origin[:-1]
    return reaction, age


def _job(args) -> dict:
    name, params, resolved, seed = args
    cfg = SimConfig.from_dict(resolved["sim"])
    r = run_sim(build_network(resolved)[0], cfg, seed)
    reaction, age = chain_latency(r.frames)
    fresh = np.array(
        [
            f.t_tx_end - f.origin_ts
            for f in r.frames
            if f.name == REQUEST and f.outcome == "ok" and f.origin_ts is not None
        ]
    )
    return {
        "experiment": name,
        "value": next(iter(params.values()), 0.0),
        "seed": seed,
        "reaction_mean_ms": reaction.mean() / 1e6,
        "reaction_max_ms": reaction.max() / 1e6,
        "age_mean_ms": age.mean() / 1e6,
        "age_max_ms": age.max() / 1e6,
        "freshest_e2e_max_ms": fresh.max() / 1e6,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--out", default="report/tables/E7_chain.csv")
    p.add_argument("--jobs", type=int, default=6)
    a = p.parse_args(argv)
    todo = []
    for name in CONFIGS:
        doc = load_doc(Path("config/experiments") / f"{name}.yaml")
        for params, d in expand(doc):
            r = resolve(d)
            todo += [(doc["name"], params, r, s) for s in r["sim"]["seeds"]]
    with ProcessPoolExecutor(a.jobs) as ex:
        df = pd.DataFrame(ex.map(_job, todo))
    g = df.groupby(["experiment", "value"], sort=False)
    t = g.agg(
        runs=("seed", "size"),
        reaction_mean_ms=("reaction_mean_ms", "mean"),
        reaction_max_ms=("reaction_max_ms", "max"),
        age_mean_ms=("age_mean_ms", "mean"),
        age_max_ms=("age_max_ms", "max"),
        freshest_e2e_max_ms=("freshest_e2e_max_ms", "max"),
    ).reset_index()
    t.round(3).to_csv(a.out, index=False)
    print(t.round(2).to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
