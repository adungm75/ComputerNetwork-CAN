"""Reaction time and data age of the AEB chain."""

from canav.analysis.chain import REQUEST, SENSE, chain_latency
from canav.busmodel import Frame

MS = 1_000_000


def _frame(name, t, dt, outcome="ok"):
    f = Frame(1, name, "x", 0, b"", t * MS, outcome=outcome)
    f.t_tx_end = (t + dt) * MS if outcome == "ok" else None
    return f


def _chain(lost=()):
    sense = [_frame(SENSE, t, 1, "dropped" if t in lost else "ok") for t in range(0, 300, 50)]
    return sense + [_frame(REQUEST, t, 2) for t in range(5, 300, 10)]


def test_reaction_and_age_without_loss():
    reaction, age = chain_latency(_chain())
    # sample at 50 k, read at 50 k + 5, acts at + 7; the event may date from the sample before
    assert set(reaction) == {57 * MS}
    assert age.max() == 57 * MS  # last request on a sample is replaced 10 ms later, at + 57


def test_a_lost_sample_adds_one_period():
    reaction, age = chain_latency(_chain(lost=(100,)))
    assert reaction.max() == 107 * MS and age.max() == 107 * MS
