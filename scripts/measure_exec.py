#!/usr/bin/env python3
"""Processing time of the online ECUs and of the per-frame detector (requires: vcan0 up).

Runs the sim2d stack on vcan0 with ``CANAV_EXEC`` set (every ECU records each cycle and each
received frame) next to a detector process that checks every frame on the bus, then writes
``report/tables/exec_times.csv``. Times are wall-clock on this computer (Python processes, no
real-time priority), not on an automotive microcontroller.

- ``cycle``: from the start of the periodic task to its last frame handed to the socket;
- ``late``: delay of the start of the task after its nominal instant;
- ``rx``: decoding, E2E check and handling of one received frame;
- detector ``frame``: per-frame rules on one frame; ``overdue``: scan of all IDs for lateness.
"""

from __future__ import annotations

import argparse
import os
import signal
import subprocess
import sys
import threading
import time
from array import array
from pathlib import Path

import numpy as np
import pandas as pd

from canav.ecu import load_dbc, make_bus
from canav.ecu.base import EXEC_ENV
from canav.experiments.online import DEFAULT_DBC, ONLINE_ECUS, run_stack

WARMUP_S = 5.0  # start-up of the processes, not counted


def detector(iface: str, path: str) -> int:
    """Child process: time every call of the per-frame rules on live traffic."""
    from canav.analysis.features import periodic_ids
    from canav.experiments.loop_detect import FrameRules

    db = load_dbc(DEFAULT_DBC)
    rules = FrameRules(db, periodic_ids(db), 2, 6)
    bus = make_bus(iface)
    stop = threading.Event()
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    frame, overdue = array("q"), array("q")
    while not stop.is_set():
        m = bus.recv(timeout=0.2)
        if m is None:
            continue
        t0 = time.monotonic_ns()
        rules.frame(t0, m.arbitration_id, bytes(m.data))
        t1 = time.monotonic_ns()
        rules.overdue(t1)
        frame.append(t1 - t0)
        overdue.append(time.monotonic_ns() - t1)
    bus.shutdown()
    np.savez(path, frame=np.array(frame), overdue=np.array(overdue))
    return 0


def _row(ecu: str, kind: str, ns: np.ndarray) -> dict:
    us = ns / 1e3
    q = np.percentile(us, [50, 99, 99.9])
    return {
        "process": ecu,
        "part": kind,
        "n": len(us),
        "p50_us": q[0],
        "p99_us": q[1],
        "p99.9_us": q[2],
        "max_us": us.max(),
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--iface", default="vcan0")
    p.add_argument("--duration", type=float, default=60.0)
    p.add_argument("--out", default="results/exec_times")
    p.add_argument("--table", default="report/tables/exec_times.csv")
    p.add_argument("--detector", default=None, help=argparse.SUPPRESS)
    a = p.parse_args()
    if a.detector:
        return detector(a.iface, a.detector)

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    os.environ[EXEC_ENV] = "1"
    npz = out / "detector.npz"
    cmd = [sys.executable, __file__, "--iface", a.iface, "--detector", str(npz)]
    child = subprocess.Popen(cmd, start_new_session=True)
    try:
        run_stack(
            out,
            iface=a.iface,
            duration=a.duration,
            stop_on_goal=False,
            gateway=None,
            metrics=False,
        )
    finally:
        child.send_signal(signal.SIGINT)
        child.wait(timeout=10)

    rows = []
    for ecu in ONLINE_ECUS:
        x = np.fromfile(out / "ecu" / f"{ecu}.exec.i64", dtype=np.int64).reshape(-1, 3)
        cyc, rx = x[x[:, 0] == 0], x[x[:, 0] == 1]
        # the first WARMUP_S of cycles; received frames: the same share of the record
        share = WARMUP_S / a.duration
        cyc, rx = cyc[int(share * len(cyc)) :], rx[int(share * len(rx)) :]
        rows += [_row(ecu, "cycle", cyc[:, 2]), _row(ecu, "late", cyc[:, 1])]
        if len(rx):
            rows.append(_row(ecu, "rx", rx[:, 2]))
    d = np.load(npz)
    for k in ("frame", "overdue"):
        rows.append(_row("detector", k, d[k][int(share * len(d[k])) :]))
    df = pd.DataFrame(rows).round(1)
    df.to_csv(a.table, index=False)
    print(df.to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
