"""Levels of suspicion and the graded braking reaction."""

from canav.experiments.closed_loop import Case, _network, run_case
from canav.experiments.loop_detect import periodic_ids, records
from canav.experiments.loop_graded import active_intervals, plan

MS = 1_000_000


def test_levels_and_plan():
    db = _network("{}")[1]
    r = run_case(Case(50, obstacle=False), 3.0)
    recs = records(r.frames, "main") if "main" in {f.bus for f in r.frames} else None
    i = recs.index[(recs["can_id"] == 0x010) & (recs["t_ns"] > 2 * 10**9)][0]
    lost, per = recs.drop(index=i), periodic_ids(db)
    args = (10**9, 3 * 10**9)
    assert active_intervals(recs, db, per, 1, 1, 1.5, 100 * MS, *args) == []
    (one,) = active_intervals(lost, db, per, 1, 1, 1.5, 100 * MS, *args)
    assert 100 * MS < one[1] - one[0] < 120 * MS
    assert active_intervals(lost, db, per, 2, 6, 2.5, 100 * MS, *args) == []
    steps = plan({"a": [(0, 10)], "b": [(5, 8)]}, {"a": 2.0, "b": 6.0})
    assert steps == ((0, 2.0), (5, 6.0), (8, 2.0), (10, 0.0))


def test_plan_brakes_and_releases():
    case = Case(50, obstacle=False, plan=((10**9, 6.0), (15 * 10**8, 0.0)))
    v = run_case(case, 3.0).speed
    assert v[90] - min(v) > 2.5 and v[-1] > min(v) + 0.5


def test_false_stop_does_not_end_the_run():
    case = Case(20, obstacle=False, plan=((10**9, 6.0), (3 * 10**9, 0.0)))
    v = run_case(case, 6.0).speed
    assert min(v) == 0.0 and len(v) == 600 and v[-1] > 1.0  # drives on after the release
