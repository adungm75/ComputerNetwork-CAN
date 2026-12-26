"""Closed-loop experiments N1, N2, N4 (N3: :mod:`canav.experiments.loop_detect`).

CLI: ``python -m canav.experiments.loop_run --config config/experiments/N1_attacks.yaml [--jobs 6]``

A YAML has ``name``, ``seeds`` (runs seeds 1..N) and ``parts``: ``{mode, case, sweep}`` with
``case`` = fields of :class:`canav.experiments.closed_loop.Case` and ``sweep`` as in
:mod:`canav.experiments.run`. ``mode: run`` simulates each case, ``mode: deadline`` searches the
longest detection time that still avoids the collision. One row per (case, seed) goes to
``results/<name>/<part>.csv``; existing files are kept unless ``--force``.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd
import yaml

from canav.experiments.closed_loop import (
    ECU_PARAMS,
    SCENARIO,
    Case,
    deadline,
    onset_ns,
    reference,
    run_case,
)
from canav.experiments.run import expand
from canav.timing.budget import l_max

_AEB = yaml.safe_load(ECU_PARAMS.read_text())["AEB"]
TTC_S, DECEL = float(_AEB["ttc_threshold"]), float(_AEB["decel_req"])
ROLL = float(yaml.safe_load(SCENARIO.read_text())["vehicle"]["roll_decel"])


def _ms(t: int | None, t0: int | None) -> float | None:
    return None if t is None or t0 is None else (t - t0) / 1e6


def job(args: tuple[str, dict, dict, int]) -> dict:
    mode, params, case_doc, seed = args
    case = Case(**case_doc, seed=seed)
    ref = reference(case)
    row = {k.removeprefix("case."): _cell(v) for k, v in params.items()} | {
        "seed": seed,
        "ref_collided": ref.collided,
        "ref_gap_m": ref.gap_min,
        "l0_ms": _ms(ref.t_brake, ref.t_cross),  # threshold crossing -> braking
        "obj_ms": _ms(ref.t_obj, ref.t_cross),
    }
    if mode == "deadline":
        onset = _ms(onset_ns(case), ref.t_cross)
        predicted = l_max(case.v_kmh / 3.6, TTC_S, DECEL) * 1e3 - onset
        # start of the search only: rolling resistance and brake build-up included
        guess = l_max(case.v_kmh / 3.6, TTC_S, case.react_decel + ROLL) - onset / 1e3
        if case.brake_ramp:
            guess -= case.react_decel / (2 * case.brake_ramp)
        d, hi = deadline(case, guess=guess)
        row |= {
            "onset_ms": onset,
            "predicted_ms": predicted,  # L_max(v) - (onset - threshold crossing)
            "deadline_ms": None if d is None else d * 1e3,
            "censored": d == hi,
        }
    else:
        r = run_case(case)
        row |= {
            "collided": r.collided,
            "v_impact_kmh": r.v_impact * 3.6,
            "gap_m": max(r.gap_min, 0.0),
            "counter_err": r.counter_err,
        }
    return row


def _cell(v):
    return json.dumps(v, sort_keys=True) if isinstance(v, dict | list) else v


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--config", required=True, nargs="+")
    p.add_argument("--part", nargs="+", default=None, help="only these parts")
    p.add_argument("--out", default="results")
    p.add_argument("--jobs", type=int, default=6)
    p.add_argument("--force", action="store_true")
    a = p.parse_args(argv)
    for path in a.config:
        doc = yaml.safe_load(Path(path).read_text())
        out = Path(a.out) / doc["name"]
        out.mkdir(parents=True, exist_ok=True)
        for part, spec in doc["parts"].items():
            csv = out / f"{part}.csv"
            if (a.part and part not in a.part) or (csv.exists() and not a.force):
                continue
            t0 = time.perf_counter()
            todo = [
                (spec["mode"], params, d["case"], seed)
                for params, d in expand(spec)
                for seed in range(1, int(doc["seeds"]) + 1)
            ]
            with ProcessPoolExecutor(a.jobs) as ex:
                rows = list(ex.map(job, todo, chunksize=4))
            pd.DataFrame(rows).to_csv(csv, index=False)
            print(f"{csv}: {len(rows)} rows, {time.perf_counter() - t0:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
