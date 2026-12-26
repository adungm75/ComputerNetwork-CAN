"""Figures and numbers of the paper (``report/paper``), in English.

Reads ``results/N*/`` and ``report/tables/*.csv`` (run ``canav.analysis.loop`` first); writes
``report/paper/figures/fig_*.pdf`` and ``report/paper/numbers.tex`` (one macro per number in the
text, so that the text cannot drift from the data).

CLI: ``python -m canav.analysis.paper``
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd

from canav.analysis.figures import CRITICAL, INK2, S1, S2, S3, plt, style
from canav.analysis.loop import add_prediction, budget_ms, half_ci, period_rule
from canav.experiments.closed_loop import EXEC_S

COL = 3.45  # [in] IEEE column width
WIDE = 7.1
TAB, RES = Path("report/tables"), Path("results")


def paper_style() -> None:
    style()
    plt.rcParams.update(
        {
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "savefig.facecolor": "white",
            "font.family": "STIXGeneral",
            "mathtext.fontset": "stix",
            "font.size": 8,
            "axes.titlesize": 8,
            "axes.titleweight": "normal",
            "legend.fontsize": 7.5,
            "lines.markersize": 4.5,
            "lines.linewidth": 1.3,
            "pdf.fonttype": 42,
        }
    )


def _save(fig, out: Path, name: str) -> None:
    fig.savefig(out / "figures" / f"{name}.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def _note(ax, x, y, text, dx=4, dy=0, ha="left") -> None:
    ax.annotate(
        text, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=7.5, color=INK2,
        va="center", ha=ha,
    )  # fmt: skip


def fig_impact(out: Path) -> None:
    d = pd.read_csv(RES / "N1/attacks.csv")
    fig, ax = plt.subplots(figsize=(COL, 2.05))
    for typ, color, label, dy in (
        ("suspend_aeb", S1, "suspension, silence,\nbus-off, masquerade", 3),
        ("flood", S2, "flood", -1),
        ("spoof_aeb", S3, "spoofed request", 0),
    ):
        g = d[d["attack.type"] == typ].groupby("v_kmh")["v_impact_kmh"]
        m = g.mean()
        ax.errorbar(m.index, m, yerr=g.apply(half_ci), color=color, marker="o", capsize=1.5)
        _note(ax, m.index[-1], m.iloc[-1], label, dy=dy)
    ax.set_xlabel("vehicle speed [km/h]")
    ax.set_ylabel("mean impact speed [km/h]")
    ax.set_xlim(8, 90)
    ax.set_xticks(range(10, 61, 10))
    ax.set_ylim(bottom=0)
    _save(fig, out, "fig_impact")


def fig_deadline(out: Path) -> None:
    n2 = pd.read_csv(RES / "N2/speed.csv")
    det = pd.read_csv(TAB / "N3_detectors.csv", dtype={"param": str})
    d = n2[(n2["attack.type"] == "suspend_aeb") & (n2["v_kmh"] >= 40)]
    g = d.groupby("v_kmh")
    m = g["deadline_ms"].mean()
    fig, ax = plt.subplots(figsize=(COL, 2.3))
    lo, hi = g["deadline_ms"].min(), g["deadline_ms"].max()
    ax.fill_between(m.index, lo, hi, color=S1, alpha=0.18, lw=0)
    ax.plot(m.index, m, color=S1, marker="o", label="deadline in closed loop (mean, min–max)")
    v = m.index.to_numpy(float)
    ax.plot(
        v, budget_ms(v) - g["onset_ms"].mean(), color=INK2, ls="--", lw=1.1,
        label=r"prediction $D(v)=L_{\max}(v)-L_0$",
    )  # fmt: skip
    s = det[(det["attack"] == "suspend_aeb") & (det["network"] == "{}") & (det["v_kmh"] == 60)]
    for kind, w, par, color, label in (
        ("window", 200.0, "3", S3, "200 ms window"),
        ("window", 100.0, "3", S2, "100 ms window"),
        ("frame", 0.0, "2/6", CRITICAL, "per-frame rules"),
    ):
        y = s[(s["detector"] == kind) & (s["window_ms"] == w) & (s["param"] == par)]
        y = float(y["detect_max_ms"].iloc[0])
        ax.axhline(y, color=color, lw=1.1)
        _note(ax, 40, y, f"{label}, slowest: {y:.0f} ms", dx=1, dy=5)
    ax.set_xlabel("vehicle speed [km/h]")
    ax.set_ylabel("time after attack onset [ms]")
    ax.set_ylim(bottom=0)
    ax.legend(loc="upper right")
    _save(fig, out, "fig_deadline")


def fig_period(out: Path) -> None:
    """Seeds in which the missing-frame rule is too late, over period and speed, with the rule."""
    t = pd.read_csv(TAB / "N4_period.csv")
    fig, ax = plt.subplots(figsize=(COL, 2.2))
    v = np.linspace(54, 63, 100)
    margin0 = period_rule(0, v)  # L_max - T_v - C_P
    ax.plot(v, margin0 / 2.5, color=INK2, ls="--", lw=1.1)
    _note(ax, 54.1, 56, r"$T=(L_{\max}(v)-T_v-C_P)/g$", dx=0)
    ok = t["late"] == 0
    ax.plot(t["v_kmh"][ok], t["period_ms"][ok], "o", color=S1, ms=6, label="in time in 30/30 runs")
    bad = t[~ok]
    ax.plot(bad["v_kmh"], bad["period_ms"], "X", color=S2, ms=6.5, label="too late in some runs")
    for r in bad.itertuples():
        _note(ax, r.v_kmh, r.period_ms, f"{r.late}/{r.runs}", dx=0, dy=9, ha="center")
    ax.set_xlabel("vehicle speed [km/h]")
    ax.set_ylabel("ObjectList period $T$ [ms]")
    ax.set_xlim(54, 63.5)
    ax.set_ylim(0, 60)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.17), ncol=2)
    _save(fig, out, "fig_period")


# ------------------------------------------------------------------------- numbers of the text
def _csv(name: str) -> pd.DataFrame:
    return pd.read_csv(TAB / f"{name}.csv", dtype={"param": str})


def _one(df: pd.DataFrame, col: str, **where):
    for k, v in where.items():
        df = df[df[k] == v]
    if len(df) != 1:
        raise ValueError(f"{len(df)} rows for {where}")
    return df[col].iloc[0]


def _det(attack: str, v: int, kind: str, w: float, par: str, col: str, network: str = "{}"):
    where = {"attack": attack, "v_kmh": v, "detector": kind, "window_ms": w, "param": par}
    return _one(_csv("N3_detectors"), col, network=network, **where)


def _dedupe(d: pd.DataFrame) -> pd.DataFrame:
    return d[~d["censored"] & d["deadline_ms"].notna()]


def deadline_errors() -> pd.DataFrame:
    """Simulated deadline minus L_max(v) - L0 of the same run, for every run with a = 6 m/s^2,
    immediate brakes and an onset just before the first braking."""
    parts = [pd.read_csv(RES / f"{x}.csv") for x in ("N2/speed", "N2/exec", "N2/fine")]
    parts += [pd.read_csv(RES / f"{x}.csv") for x in ("N4/design", "N4/period")]
    d = pd.concat([_dedupe(x) for x in parts], ignore_index=True)
    d["attack.type"] = d["attack.type"].fillna("silent_perception")
    d["v_kmh"] = d["v_kmh"].fillna(60)  # fixed in the config of N2/exec and N4/design
    return add_prediction(d)


def numbers() -> dict[str, str]:
    n1, rate = _csv("N1_attacks"), pd.read_csv(RES / "N1/flood_rate.csv")
    base = pd.read_csv(RES / "N1/baseline.csv")
    n2, on, act, ramp = (_csv(f"N2_{x}") for x in ("deadline", "onset", "reaction", "brake_ramp"))
    err = deadline_errors()
    quiet = err[err["attack.type"] != "flood"]
    fa, gr, gf = _csv("N3_false_alarms"), _csv("N5_attacks"), _csv("N5_false_alarms")
    chain, amb, att = _csv("E7_chain"), _csv("ROAD_ambient"), _csv("ROAD_attacks")
    ids = _csv("ROAD_ids").set_index("set")["ids"]
    ex = _csv("exec_times").set_index(["process", "part"])
    t = pd.read_csv(TAB / "theory_baseline.csv")

    def flood(share_period: float, scheme: str) -> pd.DataFrame:
        x = rate[np.isclose(rate["attack.period"], share_period)]
        return x[x["network.scheme"] == scheme]

    def impact(attack: str) -> float:
        return _one(n1, "v_impact_mean_kmh", **{"attack.type": attack, "v_kmh": 60})

    def reaction(value: float) -> str:
        return f"{_one(chain, 'reaction_max_ms', experiment='E7_drop', value=value):.0f}"

    def dl(attack: str, v: int, col: str = "deadline_min_ms") -> float:
        return _one(n2, col, **{"attack.type": attack, "v_kmh": v})

    def false(source: str, kind: str, w: float, par: str, col: str = "false_alarms"):
        return _one(fa, col, source=source, detector=kind, window_ms=w, param=par)

    def road(rule: str) -> pd.DataFrame:
        return amb[amb["rule"] == rule]

    road_h = road("Binning")["duration_s"].sum() / 3600
    gap = road("missing frame, g=2.5")
    fab = att[(att["kind"] == "fabrication") & (att["rule"] == "Binning")]
    late = _csv("N2_fine")
    late = late[late["v_kmh"] == 60.5]
    late50, late20 = (late[late["network"].str.contains(x)] for x in ("50 ms", "20 ms"))
    p0 = err["err_ms"]
    sc = _csv("N2_exec")
    sc = sc[sc["attack.type"] == "silent_perception"]
    cost = sum(ex.loc[("detector", x), "p99_us"] for x in ("frame", "overdue"))
    out = {
        "LoadBase": f"{100 * (t['C_s'] / t['T_s']).sum():.2f}",
        "TxObject": "0.27",
        "ExecPerception": f"{1e3 * EXEC_S['Perception']:.0f}",
        "ExecAEB": f"{1e3 * EXEC_S['AEB']:.0f}",
        "OnlineHours": f"{false('vcan0', 'frame', 0.0, '2/6', 'duration_s') / 3600:.2f}",
        "RoadHours": f"{road_h:.2f}",
        "NumDeadlineCases": f"{len(err):,}".replace(",", "{,}"),
        "ErrMinAll": f"{p0.min():.1f}",
        "ErrMaxQuiet": f"{quiet['err_ms'].max():.0f}",
        "ErrMeanSixty": f"{quiet[quiet['v_kmh'] == 60]['err_ms'].mean():.0f}",
        "ErrRollSixty": f"{quiet[quiet['v_kmh'] == 60]['err_roll_ms'].mean():.0f}",
        "NumDetectorConfigs": str(len(fa[["detector", "window_ms", "param"]].drop_duplicates())),
        "WinShortColl": str(_det("silent_perception", 60, "window", 10.0, "3", "collisions")),
        "WinLongColl": str(_det("silent_perception", 60, "window", 200.0, "3", "collisions")),
        "ImpactSuspend": f"{impact('suspend_aeb'):.1f}",
        "ImpactFlood": f"{impact('flood'):.1f}",
        "SpoofColl": str(_one(n1, "collisions", **{"attack.type": "spoof_aeb", "v_kmh": 60})),
        "FloodFullImpact": f"{flood(0.00027, 'safety_first')['v_impact_kmh'].mean():.1f}",
        "FloodNinetyImpact": f"{flood(0.0003, 'safety_first')['v_impact_kmh'].mean():.1f}",
        "FloodNaiveColl": str(flood(0.00032, "naive")["collided"].sum()),
        "FloodSafeColl": str(flood(0.00032, "safety_first")["collided"].sum()),
        "BaseRuns": str(len(base)),
        "LmaxSixty": f"{budget_ms(60):.0f}",
        "DForty": f"{dl('suspend_aeb', 40):.0f}",
        "DFifty": f"{dl('suspend_aeb', 50):.0f}",
        "DSixty": f"{dl('suspend_aeb', 60):.0f}",
        "DFloodFiftyMean": f"{dl('flood', 50, 'deadline_mean_ms'):.0f}",
        "OnsetLateMin": f"{on[on['onset_s'] > 0]['deadline_min_ms'].min():.0f}",
        "ReactEight": f"{_one(act, 'deadline_min_ms', v_kmh=60, react_decel=8.0):.0f}",
        "ReactWeakLost": str(act[act["react_decel"] <= 4]["infeasible"].sum()),
        "ReactWeakRuns": str(act[act["react_decel"] <= 4]["runs"].sum()),
        "RampFifty": f"{_one(ramp, 'deadline_min_ms', v_kmh=50):.0f}",
        "RampSixtyBase": str(_one(ramp, "baseline_collisions", v_kmh=60)),
        "DSilentFour": f"{_one(sc, 'deadline_min_ms', exec_scale=4.0):.0f}",
        "FrameFlood": f"{_det('flood', 60, 'frame', 0.0, '2/6', 'detect_max_ms'):.1f}",
        "FrameSuspend": f"{_det('suspend_aeb', 60, 'frame', 0.0, '2/6', 'detect_max_ms'):.0f}",
        "FrameSilent": f"{_det('silent_perception', 60, 'frame', 0.0, '2/6', 'detect_max_ms'):.0f}",
        "BinningSpoof": f"{_det('spoof_aeb', 60, 'binning', 0.0, '3.5', 'detect_max_ms'):.0f}",
        "LateFifty": str(late50["late"].sum()),
        "LateTwenty": str(late20["late"].sum()),
        "RulePeriodSixty": f"{math.floor(period_rule(0, 60) / 2.5)}",
        "ReactionBase": f"{_one(chain, 'reaction_max_ms', experiment='E0'):.0f}",
        "ReactionLossOne": reaction(0.01),
        "ReactionLossTen": reaction(0.1),
        "FreshestLoss": f"{chain['freshest_e2e_max_ms'][:4].max():.0f}",
        "DetectorCost": f"{cost / 1e3:.2f}",
        "LossyStrict": str(false("lossy", "frame", 0.0, "1/1")),
        "LossyTolerant": str(false("lossy", "frame", 0.0, "2/6")),
        "LossyWindow": str(false("lossy", "window", 100.0, "3")),
        "LossySeconds": f"{false('lossy', 'frame', 0.0, '2/6', 'duration_s'):.0f}",
        "OnlineFrame": str(false("vcan0", "frame", 0.0, "2/6")),
        "OnlineBound": f"{false('vcan0', 'frame', 0.0, '2/6', 'per_hour_hi_if_zero'):.1f}",
        "OnlineWindow": str(false("vcan0", "window", 100.0, "3")),
        "RoadGapRate": f"{gap['episodes'].sum() / road_h:.0f}",
        "RoadGapClean": str((gap["episodes"] == 0).sum()),
        "RoadCaptures": str(len(gap)),
        "RoadBinningRate": f"{road('Binning')['episodes'].sum() / road_h:.0f}",
        "RoadGapLongRate": f"{road('missing frame, g=4.5')['episodes'].sum() / road_h:.0f}",
        "RoadUnknown": str(road("unknown ID")["episodes"].sum()),
        "RoadIds": str(ids["IDs in the training capture"]),
        "RoadMonitored": str(ids["monitored, g=2.5"]),
        "RoadFabMedian": f"{fab['detect_ms'].median():.0f}",
        "RoadFabMax": f"{fab['detect_ms'].max():.0f}",
    }
    for key, pol in (("Full", "full@confirm"), ("Light", "light@suspect+full@confirm"),
                     ("Late", "light@confirm+full@persist")):  # fmt: skip
        out[f"Graded{key}Coll"] = str(gr[gr["policy"] == pol]["collisions"].sum())
        for name, loss in (("Low", 0.001), ("High", 0.01)):
            r = gf[(gf["policy"] == pol) & np.isclose(gf["loss"], loss)].iloc[0]
            out[f"Graded{key}Drop{name}"] = f"{r['speed_drop_mean_kmh']:.0f}"
    for name, kind in (("Fab", "fabrication"), ("Masq", "masquerade"), ("Fuzz", "fuzzing")):
        for suffix, rule in (
            ("Unknown", "unknown ID"), ("Binning", "Binning"), ("Gap", "missing frame, g=2.5"),
        ):  # fmt: skip
            x = att[(att["kind"] == kind) & (att["rule"] == rule)]["detected"]
            out[f"Road{name}{suffix}"] = f"{x.sum()}/{len(x)}"
    out["GradedRuns"] = str(gr[gr["policy"] == "full@confirm"]["runs"].sum())
    return out


def rows() -> dict[str, str]:
    """Bodies of the generated tables."""

    def body(lines: list[list[str]]) -> str:
        return "%\n" + "".join(" & ".join(x) + " \\\\\n" for x in lines)

    ex = _csv("exec_times").set_index(["process", "part"])
    names = {"ChassisSensors": "Chassis sensors", "GNSS": "GNSS", "Perception": "Perception",
             "Planning": "Planning", "Control": "Control", "AEB": "AEB",
             "BodyHMI": "Body/HMI"}  # fmt: skip
    t_exec = [
        [label]
        + [f"{ex.loc[(k, 'cycle'), c] / 1e3:.2f}" for c in ("p50_us", "p99_us", "max_us")]
        + [f"{1e3 * EXEC_S[k]:.0f}"]
        for k, label in names.items()
    ]
    det_ms = ex.loc[("detector", "frame"), ["p50_us", "p99_us", "max_us"]] / 1e3
    t_exec.append(["Detector, per frame", *(f"{x:.2f}" for x in det_ms), "0"])

    kinds = [("Per frame, $2/6$", "frame", 0.0, "2/6")]
    kinds += [(f"Window {w:.0f}\\ms", "window", w, "3") for w in (10.0, 20.0, 50.0, 100.0, 200.0)]
    kinds.append((r"Binning~\cite{blevins2021}", "binning", 0.0, "3.5"))
    attacks = ("flood", "suspend_aeb", "silent_perception", "spoof_aeb", "masquerade_aeb")
    t_det = []
    for label, kind, w, par in kinds:
        cells = []
        for a in attacks:
            c, m = (_det(a, 60, kind, w, par, x) for x in ("collisions", "detect_max_ms"))
            cells += [str(c), "--" if np.isnan(m) else "$<$1" if m < 1 else f"{m:.0f}"]
        t_det.append([label, *cells])

    n4 = _csv("N4_design")
    n4 = n4[n4["attack.type"] == "silent_perception"]
    designs = [
        ("Baseline", "gốc (500 kbit/s, 50 ms)"), ("250\\,kbit/s", "250 kbit/s"),
        ("1\\,Mbit/s", "1000 kbit/s"), ("AEB at low priority", "ID naive"),
        ("Two buses, gateway", "2 bus"), ("\\texttt{ObjectList} 20\\ms", "ObjectList 20 ms"),
        ("\\texttt{ObjectList} 10\\ms", "ObjectList 10 ms"),
    ]  # fmt: skip
    t_design = []
    for label, key in designs:
        r = n4[n4["network"] == key].iloc[0]
        cols = ("l0_max_ms", "deadline_min_ms", "gap_rule_max_ms")
        t_design.append([label, *(f"{r[c]:.0f}" for c in cols), f"{r['in_time']}/{r['runs']}"])

    n5, f5 = _csv("N5_attacks"), _csv("N5_false_alarms")
    t_graded = []
    for label, pol in (
        ("Full if confirmed", "full@confirm"), ("Full if suspected", "full@suspect"),
        ("Light if suspected, full if confirmed", "light@suspect+full@confirm"),
        ("Light if confirmed, full if persistent", "light@confirm+full@persist"),
    ):  # fmt: skip
        g = n5[n5["policy"] == pol]
        cells = [f"{g['collisions'].sum()}/{g['runs'].sum()}"]
        for loss in (0.001, 0.01):
            r = f5[(f5["policy"] == pol) & np.isclose(f5["loss"], loss)].iloc[0]
            cells += [f"{100 * r['braking_share']:.0f}", f"{r['speed_drop_mean_kmh']:.0f}"]
        t_graded.append([label, *cells])

    e = _csv("N2_exec")
    t_scale = []
    for k in (0.0, 1.0, 2.0, 4.0):
        cells = [f"{k:.0f}"]
        for a in ("suspend_aeb", "silent_perception"):
            r = e[(e["attack.type"] == a) & (e["exec_scale"] == k)].iloc[0]
            cells += [f"{r['l0_max_ms']:.0f}", f"{r['deadline_min_ms']:.0f}"]
        t_scale.append(cells)
    tables = {"RowsExec": t_exec, "RowsDetectors": t_det, "RowsDesign": t_design,
              "RowsGraded": t_graded, "RowsScale": t_scale}  # fmt: skip
    return {k: body(v) for k, v in tables.items()}


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--out", default="report/paper")
    a = p.parse_args(argv)
    out = Path(a.out)
    (out / "figures").mkdir(parents=True, exist_ok=True)
    paper_style()
    fig_impact(out)
    fig_deadline(out)
    fig_period(out)
    macros = numbers() | rows()
    text = "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in macros.items())
    (out / "numbers.tex").write_text("% generated by canav.analysis.paper\n" + text)
    print(f"wrote {out}/figures/fig_*.pdf, {out}/numbers.tex ({len(macros)} macros)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
