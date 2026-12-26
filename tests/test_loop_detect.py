"""Detectors of N3 on closed-loop traffic."""

import json

import pytest

from canav.experiments.loop_detect import (
    FrameRules,
    _clean,
    _network,
    attack_job,
    binning_alarms,
    frame_alarms,
    periodic_ids,
)

DB = _network("{}")[1]
PERIODS = periodic_ids(DB)
CFG = json.dumps(
    {
        "windows_s": [0.1],
        "ks": [3],
        "frame_m_of_n": [[2, 6]],
        "binning_alpha": 3.5,
        "train": {"seeds": [101], "v_kmh": 50, "duration_s": 3, "faults": []},
    }
)


def test_no_alarm_on_clean_traffic_and_single_loss_needs_1_of_1():
    recs = _clean(1, 50, 3.0, (), {})
    t1 = 3 * 10**9
    assert len(frame_alarms(recs, DB, PERIODS, 1, 1, 10**9, t1)) == 0
    assert len(binning_alarms(recs, PERIODS, 3.5, 10**9, t1)) == 0
    i = recs.index[(recs["can_id"] == 0x010) & (recs["t_ns"] > 2 * 10**9)][0]
    lost = recs.drop(index=i)
    assert len(frame_alarms(lost, DB, PERIODS, 1, 1, 10**9, t1)) == 1
    assert len(frame_alarms(lost, DB, PERIODS, 2, 6, 10**9, t1)) == 0


def test_live_overdue():
    r = FrameRules(DB, PERIODS, 2, 6)
    r.frame(0, 0x010, bytes(4))
    assert r.overdue(25_000_000) == [] and r.overdue(25_000_001) == [0x010]


@pytest.mark.parametrize("attack", ["flood", "suspend_aeb"])
def test_detection_time_bounds(attack):
    rows = {r["detector"]: r for r in attack_job((CFG, {}, attack, 60, 1))}
    assert 0 < rows["frame"]["detect_ms"] <= 27 and 0 < rows["window"]["detect_ms"] <= 200
    assert not rows["frame"]["collided"]
    assert rows["binning"]["detect_ms"] is None and rows["binning"]["collided"]


def test_masquerade_is_not_detected():
    assert all(r["detect_ms"] is None for r in attack_job((CFG, {}, "masquerade_aeb", 60, 1)))
