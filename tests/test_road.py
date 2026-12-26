"""Timing rules on candump logs without a message matrix (ROAD)."""

import numpy as np

from canav.experiments.road import _match, alarms, episodes, load, train


def _log(tmp_path, rows):
    p = tmp_path / "x.log"
    p.write_text("".join(f"({t / 1e6:.6f}) can0 {i:03X}#{d}\n" for t, i, d in rows))
    return p


def test_load_and_rules(tmp_path):
    base = [(1_000_000 + 10_000 * k, 0x100, "00FF") for k in range(300)]
    t, ids, pay = load(_log(tmp_path, base), data=True)
    assert t[1] - t[0] == 10_000_000 and set(ids) == {0x100} and pay[0] == "00FF"
    model = train(t, ids)
    assert all(len(a) == 0 for a, _ in alarms(t, ids, model).values())

    # three lost frames, an unknown ID and an injection right after every genuine frame
    test = [r for k, r in enumerate(base) if k not in (100, 101, 102)]
    test += [(1_000_000 + 10_000 * k + 100, 0x100, "FFFF") for k in range(200, 260)]
    test = sorted([*test, (2_500_050, 0x222, "00")])
    t, ids, _ = load(_log(tmp_path, test))
    a = alarms(t, ids, model)
    assert len(a["missing frame, g=2.5"][0]) == 1 and len(a["missing frame, g=4.5"][0]) == 0
    assert a["missing frame, g=2.5"][0][0] == (1_000_000 + 99 * 10_000 + 25_000) * 1000
    assert len(a["unknown ID"][0]) == 1
    assert len(a["Binning"][0]) and a["Binning"][0].min() < (1_000_000 + 204 * 10_000) * 1000


def test_match_and_episodes():
    assert _match(np.array(["00ff", "0000", "00"]), "XXFF").tolist() == [True, False, False]
    assert episodes(np.array([0, 5 * 10**8, 3 * 10**9])) == 2
