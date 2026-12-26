"""Closed loop SimPy bus + sim2d vehicle, with the online ECU classes."""

import pytest

from canav.experiments.closed_loop import ATTACKS, Case, deadline, reference, run_case


def test_no_attack_no_collision_and_aeb_brakes():
    for v in (10, 60):
        r = run_case(Case(v))
        assert not r.collided and r.gap_min > 0
        assert r.t_brake is not None and r.counter_err == r.crc_err == 0


def test_same_seed_same_result():
    a, b = (run_case(Case(60, 3, attack={"type": "flood"})) for _ in range(2))
    assert a == b


def test_load_matches_theory():
    r = run_case(Case(50, obstacle=False), duration_s=3.0)
    bits = sum(f.bits for f in r.frames if f.outcome == "ok" and f.t_tx_end > 10**9)
    assert bits / 500_000 / (r.t_end / 1e9 - 1) == pytest.approx(0.1758, abs=5e-4)


@pytest.mark.parametrize("attack", [a for a in ATTACKS if a != "spoof_aeb"])
def test_undetected_attack_collides_and_fast_detection_avoids(attack):
    ref = "obj" if attack == "silent_perception" else "brake"
    case = Case(50, attack={"type": attack})
    r = run_case(case)
    assert r.collided and r.t_onset == getattr(reference(case), f"t_{ref}") - 1_000_000
    fast = run_case(Case(50, attack={"type": attack}, detect_s=0.0))
    assert not fast.collided and fast.t_react == fast.t_onset


def test_masquerade_leaves_no_e2e_error():
    r = run_case(Case(50, attack={"type": "masquerade_aeb"}))
    assert r.collided and r.counter_err == r.crc_err == 0


def test_brake_ramp_shortens_the_margin():
    assert run_case(Case(50, brake_ramp=30.0)).gap_min < run_case(Case(50)).gap_min


def test_two_buses_and_naive_ids():
    topo = {
        "buses": {"chassis": None, "adas": None},
        "gateway_delay": 0.0005,
        "nodes": {n: "chassis" for n in ("ChassisSensors", "Control", "AEB")}
        | {n: "adas" for n in ("Perception", "Planning", "BodyHMI", "GNSS")}
        | {n: "chassis" for n in ("SteeringActuator", "ThrottleBrakeActuator")},
    }
    r = run_case(Case(60, network={"scheme": "naive", "topology": topo}))
    assert not r.collided and r.t_brake is not None


def test_deadline_separates_safe_from_collision():
    from dataclasses import replace

    case = Case(60, 2, attack={"type": "flood"})
    d, hi = deadline(case, tol=0.01)
    assert 0 < d < hi
    assert not run_case(replace(case, detect_s=d)).collided
    assert run_case(replace(case, detect_s=d + 0.01)).collided


@pytest.mark.parametrize("attack", ["flood", "suspend_aeb", "busoff_aeb", "masquerade_aeb"])
def test_default_onset_blocks_the_first_braking(attack):
    case = Case(50, attack={"type": attack})
    ref, r = reference(case), run_case(case)
    assert r.t_brake is None and r.t_onset < ref.t_brake
