"""Tables and figures of the closed-loop experiments N1-N5.

Reads ``results/N*/*.csv``; writes ``report/tables/N*.csv``, ``report/figures/fig10-13*.png`` and
``docs/results_closed_loop.md`` (every number of the paper draft comes from there).

Collision rates carry a Wilson 95 % interval; means a t interval (n = seeds).

CLI: ``python -m canav.analysis.loop``
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from canav.analysis.detector import GAP_FACTOR
from canav.analysis.figures import CRITICAL, INK2, S1, S2, S3, plt, style
from canav.experiments.closed_loop import ECU_PARAMS, EXEC_S, SCENARIO
from canav.timing.budget import KMH, l_max

Z95 = 1.959964
T95 = {29: 2.045}  # two-sided 95 % t quantile for 30 seeds
_AEB = yaml.safe_load(ECU_PARAMS.read_text())["AEB"]
TTC, DECEL = float(_AEB["ttc_threshold"]), float(_AEB["decel_req"])
ROLL = float(yaml.safe_load(SCENARIO.read_text())["vehicle"]["roll_decel"])
ATTACK_VI = {
    "flood": "flood 0x000",
    "flood_adas": "flood trên bus ADAS",
    "silent_perception": "Perception im lặng",
    "suspend_aeb": "chặn AEB_BrakeRequest",
    "busoff_aeb": "bus-off node AEB",
    "spoof_aeb": "chèn AEB giả",
    "masquerade_aeb": "mạo danh AEB",
}


def wilson(k: int, n: int) -> tuple[float, float]:
    p, z = k / n, Z95
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z / (1 + z * z / n) * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, c - h), min(1.0, c + h)


def half_ci(x: pd.Series) -> float:
    n = len(x)
    return float(T95.get(n - 1, Z95) * x.std(ddof=1) / np.sqrt(n)) if n > 1 else 0.0


def budget_ms(v_kmh, decel: float = DECEL):
    return l_max(np.asarray(v_kmh) * KMH, TTC, decel) * 1e3


def network_name(cell: str) -> str:
    d = json.loads(cell) if isinstance(cell, str) else {}
    if not d:
        return "gốc (500 kbit/s, 50 ms)"
    if "topology" in d:
        return "2 bus"
    if "scheme" in d:
        return "ID naive"
    if "bitrate" in d:
        return f"{d['bitrate'] // 1000} kbit/s"
    return f"ObjectList {d['obj_period'] * 1000:.0f} ms"


# --------------------------------------------------------------------------------- tables
def outcome_table(df: pd.DataFrame, by: list[str]) -> pd.DataFrame:
    rows = []
    for key, g in df.groupby(by, sort=False):
        k, n = int(g["collided"].sum()), len(g)
        lo, hi = wilson(k, n)
        hit = g.loc[g["collided"], "v_impact_kmh"]
        rows.append(
            dict(zip(by, key if isinstance(key, tuple) else (key,), strict=True))
            | {
                "runs": n,
                "collisions": k,
                "rate": k / n,
                "rate_lo": lo,
                "rate_hi": hi,
                "v_impact_mean_kmh": hit.mean() if k else 0.0,
                "v_impact_max_kmh": hit.max() if k else 0.0,
                "gap_min_m": g["gap_m"].min(),
            }
        )
    return pd.DataFrame(rows)


def deadline_table(df: pd.DataFrame, by: list[str]) -> pd.DataFrame:
    rows = []
    for key, g in df.groupby(by, sort=False, dropna=False):
        d = g["deadline_ms"]
        rows.append(
            dict(zip(by, key if isinstance(key, tuple) else (key,), strict=True))
            | {
                "runs": len(g),
                "infeasible": int(d.isna().sum()),
                "censored": int(g["censored"].sum()),
                "deadline_min_ms": d.min(),
                "deadline_mean_ms": d.mean(),
                "deadline_ci_ms": half_ci(d.dropna()),
                "deadline_max_ms": d.max(),
                "onset_mean_ms": g["onset_ms"].mean(),
                "l0_mean_ms": g["l0_ms"].mean(),
                "l0_max_ms": g["l0_ms"].max(),
            }
        )
    return pd.DataFrame(rows)


def add_prediction(d: pd.DataFrame, decel: pd.Series | float = DECEL) -> pd.DataFrame:
    """error = simulated deadline - [L_max(v) - onset], with a = AEB only / AEB + rolling."""
    d = d.copy()
    for name, a in (("err_ms", decel), ("err_roll_ms", decel + ROLL)):
        d[name] = d["deadline_ms"] - (l_max(d["v_kmh"] * KMH, TTC, a) * 1e3 - d["onset_ms"])
    return d


def detector_table(df: pd.DataFrame) -> pd.DataFrame:
    keys = ["network", "attack", "v_kmh", "detector", "window_ms", "param"]
    t = outcome_table(df, keys)
    g = df.groupby(keys, sort=False)["detect_ms"]
    extra = pd.DataFrame(
        {"detected": g.count(), "detect_mean_ms": g.mean(), "detect_max_ms": g.max()}
    ).reset_index()
    return t.merge(extra, on=keys)


def false_table(df: pd.DataFrame) -> pd.DataFrame:
    g = df.groupby(["source", "detector", "window_ms", "param"], sort=False)
    t = g[["false_alarms", "raw_alarms", "duration_s"]].sum().reset_index()
    t["per_hour"] = t["false_alarms"] / t["duration_s"] * 3600
    # zero events: 95 % upper bound of a Poisson rate = 3 / T
    t["per_hour_hi_if_zero"] = np.where(t["false_alarms"] == 0, 3 / t["duration_s"] * 3600, np.nan)
    return t


# -------------------------------------------------------------------------------- figures
def _save(fig, out: Path, name: str) -> None:
    fig.savefig(out / name, dpi=200, bbox_inches="tight")
    plt.close(fig)


def _name(ax, x, y, text, dy=0, ha="left", dx=6) -> None:
    ax.annotate(
        text, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=8, color=INK2,
        va="center", ha=ha,
    )  # fmt: skip


def fig_attacks(n1: pd.DataFrame, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(6, 3.6))
    for typ, color, label, dy in (
        ("suspend_aeb", S1, "chặn / im lặng / bus-off / mạo danh", 4),
        ("flood", S2, "flood (watchdog phanh nhẹ)", -4),
        ("spoof_aeb", S3, "chèn AEB giả", 0),
    ):
        g = n1[n1["attack.type"] == typ].groupby("v_kmh")["v_impact_kmh"]
        m, ci = g.mean(), g.apply(half_ci)
        ax.errorbar(m.index, m, yerr=ci, color=color, marker="o", capsize=2)
        _name(ax, m.index[-1], m.iloc[-1], label, dy)
    ax.set_xlabel("tốc độ xe [km/h]")
    ax.set_ylabel("tốc độ va chạm trung bình [km/h]")
    ax.set_xlim(5, 95)
    ax.set_xticks(range(10, 61, 10))
    ax.set_ylim(bottom=0)
    ax.set_title("Tấn công không bị phát hiện", loc="left")
    _save(fig, out, "fig10_attack_impact.png")


def fig_deadline(n2: pd.DataFrame, det: pd.DataFrame, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(6, 3.8))
    d = n2[(n2["attack.type"] == "suspend_aeb") & (n2["v_kmh"] >= 40)]
    g = d.groupby("v_kmh")
    m = g["deadline_ms"].mean()
    ax.fill_between(
        m.index, g["deadline_ms"].min(), g["deadline_ms"].max(), color=S1, alpha=0.18, lw=0
    )
    ax.plot(m.index, m, color=S1, marker="o")
    _name(ax, 45, m.loc[45], "thời hạn mô phỏng (trung bình, min–max)")
    v = np.linspace(40, 60, 50)
    onset = d["onset_ms"].mean()
    ax.plot(v, budget_ms(v) - onset, color=INK2, ls="--", lw=1.2)
    _name(ax, 52, budget_ms(52) - onset, "L_max(v) − L0", -10, "right", -4)
    ax.set_xticks(range(40, 61, 5))
    s = det[(det["attack"] == "suspend_aeb") & (det["network"] == "{}") & (det["v_kmh"] == 60)]
    for kind, w, par, color, label in (
        ("window", 100.0, "3", S2, "cửa sổ 100 ms (chậm nhất)"),
        ("frame", 0.0, "2/6", S3, "luật từng frame (chậm nhất)"),
    ):
        y = s[(s["detector"] == kind) & (s["window_ms"] == w) & (s["param"] == par)]
        y = float(y["detect_max_ms"].iloc[0])
        ax.axhline(y, color=color, lw=1.6)
        _name(ax, 40, y, f"{label}: {y:.0f} ms", 6, dx=2)
    ax.set_xlabel("tốc độ xe [km/h]")
    ax.set_ylabel("thời gian từ lúc tấn công [ms]")
    ax.set_ylim(bottom=0)
    ax.set_title("Thời hạn phát hiện khi AEB_BrakeRequest bị chặn", loc="left")
    _save(fig, out, "fig11_detection_deadline.png")


def fig_detectors(det: pd.DataFrame, out: Path) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(9, 3.2), sharey=True)
    d = det[(det["network"] == "{}") & (det["v_kmh"] == 60)]
    kinds = [("frame", 0.0, "2/6", "từng\nframe")]
    kinds += [("window", w, "3", f"{w:.0f}") for w in (10.0, 20.0, 50.0, 100.0, 200.0)]
    for ax, typ in zip(axes, ("flood", "suspend_aeb", "silent_perception"), strict=True):
        for i, (kind, w, par, _) in enumerate(kinds):
            r = d[(d["attack"] == typ) & (d["detector"] == kind)]
            r = r[(r["window_ms"] == w) & (r["param"] == par)].iloc[0]
            c = 100 * r["rate"]
            ax.bar(i, c, width=0.62, color=S1)
            ax.errorbar(
                i, c, yerr=[[c - 100 * r["rate_lo"]], [100 * r["rate_hi"] - c]],
                color=INK2, capsize=2, lw=1,
            )  # fmt: skip
        ax.set_xticks(range(len(kinds)), [k[3] for k in kinds])
        ax.set_title(ATTACK_VI[typ], loc="left")
        ax.set_xlabel("cửa sổ [ms], k = 3")
        ax.grid(axis="x", visible=False)
        ax.set_ylim(0, 105)
    axes[0].set_ylabel("tỉ lệ va chạm ở 60 km/h [%]")
    _save(fig, out, "fig12_detector_outcome.png")


def period_rule(period_ms, v_kmh) -> np.ndarray:
    """Margin [ms] of the design rule ``g T + T_v + C_P <= L_max(v)`` (>= 0: safe).

    Worst case for a silent Perception: the first batch that would trigger AEB is sampled up to
    T + T_v after the threshold crossing (T_v = vehicle step, C_P = Perception's execution time);
    if it is lost, the previous one is T older and the missing-frame rule fires g T after it.
    """
    t_v = 1e3 * float(yaml.safe_load(SCENARIO.read_text())["dt"])
    need = GAP_FACTOR * np.asarray(period_ms) + t_v + 1e3 * EXEC_S["Perception"]
    return budget_ms(v_kmh) - need


def period_table(df: pd.DataFrame) -> pd.DataFrame:
    df = df.assign(period_ms=[1e3 * json.loads(x)["obj_period"] for x in df["network"]])
    df["late"] = ~(gap_rule_times(df) <= df["deadline_ms"])
    keys = ["period_ms", "v_kmh"]
    t = deadline_table(df, keys)
    t["late"] = df.groupby(keys, sort=False)["late"].sum().to_numpy()
    t["baseline_collisions"] = df.groupby(keys, sort=False)["ref_collided"].sum().to_numpy()
    t["rule_margin_ms"] = period_rule(t["period_ms"], t["v_kmh"])
    return t


def graded_tables(res: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    a = pd.read_csv(res / "N5/attacks.csv")
    ta = outcome_table(a, ["policy", "attack", "v_kmh"])
    first = a.groupby(["policy", "attack", "v_kmh"], sort=False)["first_ms"].max()
    ta["first_max_ms"] = first.to_numpy()
    f = pd.read_csv(res / "N5/false_alarms.csv")
    g = f.groupby(["policy", "loss"], sort=False)
    tf = g[["duration_s", "episodes", "full_episodes", "braking_s", "distance_lost_m"]].sum()
    tf["speed_drop_max_kmh"] = g["speed_drop_max_kmh"].max()
    tf["speed_drop_mean_kmh"] = g["speed_drop_max_kmh"].mean()  # mean over runs of the worst drop
    tf = tf.reset_index()
    tf["braking_share"] = tf["braking_s"] / tf["duration_s"]
    o = pd.read_csv(res / "N5/online.csv").groupby("level", sort=False)
    to = o[["episodes", "duration_s"]].sum().reset_index()
    to["per_hour"] = to["episodes"] / to["duration_s"] * 3600
    to["per_hour_hi_if_zero"] = np.where(to["episodes"] == 0, 3 / to["duration_s"] * 3600, np.nan)
    return ta, tf, to


def fig_design(n4: pd.DataFrame, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    d = n4[n4["attack.type"] == "silent_perception"].copy()
    d["design"] = d["network"].map(network_name)
    g = d.groupby("design", sort=False)
    names = list(g.groups)
    for i, (_, x) in enumerate(g):
        lo, hi, mean = x["deadline_ms"].min(), x["deadline_ms"].max(), x["deadline_ms"].mean()
        ax.plot([lo, hi], [i, i], color=S1, lw=5, alpha=0.3, solid_capstyle="round")
        ax.plot(
            mean, i, "o", color=S1, ms=8, label="thời hạn (trung bình, min–max)" if i == 0 else None
        )
        ax.plot(
            x["gap_rule_ms"].max(), i, "D", color=CRITICAL, ms=7,
            label="luật thiếu frame phát hiện (chậm nhất)" if i == 0 else None,
        )  # fmt: skip
    ax.set_yticks(range(len(names)), names)
    ax.invert_yaxis()
    ax.grid(axis="y", visible=False)
    ax.set_xlim(left=0)
    ax.set_xlabel("thời gian từ lúc Perception im lặng [ms], 60 km/h")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.16), ncol=2, fontsize=8)
    _save(fig, out, "fig13_design_deadline.png")


# --------------------------------------------------------------------------------- report
def md(df: pd.DataFrame, digits: int = 1) -> str:
    def cell(v) -> str:
        if isinstance(v, float | np.floating):
            return "–" if np.isnan(v) else f"{v:.{digits}f}"
        return str(v)

    head = "| " + " | ".join(df.columns) + " |\n|" + "---|" * len(df.columns)
    body = "\n".join("| " + " | ".join(cell(v) for v in r) + " |" for r in df.to_numpy(object))
    return f"{head}\n{body}\n"


def rate(r) -> str:
    return f"{r.collisions}/{r.runs} [{100 * r.rate_lo:.0f}–{100 * r.rate_hi:.0f} %]"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    p.add_argument("--results", default="results")
    p.add_argument("--tables", default="report/tables")
    p.add_argument("--figures", default="report/figures")
    p.add_argument("--doc", default="docs/results_closed_loop.md")
    a = p.parse_args(argv)
    res, tab, fig = Path(a.results), Path(a.tables), Path(a.figures)
    style()

    def load(name: str) -> pd.DataFrame:
        return pd.read_csv(res / f"{name}.csv")

    base, n1, rates = load("N1/baseline"), load("N1/attacks"), load("N1/flood_rate")
    sp, onset = load("N2/speed"), load("N2/onset")
    react, ramp, fine = load("N2/react"), load("N2/ramp"), load("N2/fine")
    att, false = load("N3/attacks"), load("N3/false_alarms")
    design = load("N4/design")
    f1, f2 = load("N4/flood_one_bus"), load("N4/flood_adas")

    t1 = outcome_table(n1, ["attack.type", "v_kmh"])
    t1b = outcome_table(base, ["v_kmh"])
    t1r = outcome_table(rates, ["network.scheme", "attack.period"])
    sp = add_prediction(sp)
    t2 = deadline_table(sp, ["attack.type", "v_kmh"])
    e = sp[~sp["censored"]].groupby(["attack.type", "v_kmh"])[["err_ms", "err_roll_ms"]]
    t2 = t2.merge(e.mean().reset_index(), on=["attack.type", "v_kmh"], how="left")
    t2o = deadline_table(onset, ["onset_s"])
    t2a = deadline_table(react, ["v_kmh", "react_decel"])
    ex = load("N2/exec").assign(v_kmh=60)  # fixed in the config, so not a column
    keys = ["attack.type", "exec_scale"]
    t2e = deadline_table(ex, keys)
    t2e["err_ms"] = add_prediction(ex).groupby(keys, sort=False)["err_ms"].mean().to_numpy()
    t4p = period_table(load("N4/period").assign(**{"attack.type": "silent_perception"}))
    t5 = graded_tables(res)
    t2r = deadline_table(ramp, ["v_kmh"])
    t2r["baseline_collisions"] = ramp.groupby("v_kmh")["ref_collided"].sum().to_numpy()
    fine["gap_rule_ms"] = gap_rule_times(fine.assign(**{"attack.type": "silent_perception"}))
    late = fine["gap_rule_ms"] > fine["deadline_ms"]
    t2f = deadline_table(fine, ["network", "v_kmh"])
    t2f["late"] = late.groupby([fine["network"], fine["v_kmh"]], sort=False).sum().to_numpy()
    t2f["network"] = t2f["network"].map(network_name)
    att["network"] = att["network"].astype(str)
    att["param"] = att["param"].astype(str)
    t3 = detector_table(att)
    t3f = false_table(false.assign(param=false["param"].astype(str)))
    gap = gap_rule_times(design)
    design = design.assign(gap_rule_ms=gap)
    t4 = deadline_table(design, ["attack.type", "network"])
    g = design.groupby(["attack.type", "network"], sort=False)
    t4["gap_rule_max_ms"] = g["gap_rule_ms"].max().to_numpy()
    in_time = (design["gap_rule_ms"] <= design["deadline_ms"]).groupby(
        [design["attack.type"], design["network"]], sort=False
    )
    t4["in_time"] = in_time.sum().to_numpy()
    t4["network"] = t4["network"].map(network_name)
    t4f = pd.concat(
        [
            deadline_table(f1, ["v_kmh"]).assign(case="1 bus"),
            deadline_table(f2, ["v_kmh"]).assign(case="2 bus, flood trên ADAS"),
        ]
    )
    tab.mkdir(parents=True, exist_ok=True)
    for name, t in {
        "N1_baseline": t1b, "N1_attacks": t1, "N1_flood_rate": t1r, "N2_deadline": t2,
        "N2_onset": t2o, "N2_reaction": t2a, "N2_brake_ramp": t2r, "N2_fine": t2f,
        "N3_detectors": t3,
        "N3_false_alarms": t3f, "N4_design": t4, "N4_flood": t4f, "N2_exec": t2e, "N4_period": t4p,
        "N5_attacks": t5[0], "N5_false_alarms": t5[1], "N5_online": t5[2],
    }.items():  # fmt: skip
        t.round(4).to_csv(tab / f"{name}.csv", index=False)

    fig.mkdir(parents=True, exist_ok=True)
    fig_attacks(n1, fig)
    fig_deadline(sp, t3, fig)
    fig_detectors(t3, fig)
    fig_design(design, fig)
    Path(a.doc).write_text(
        report(t1b, t1, t1r, t2, t2o, t2a, t2r, t2f, t3, t3f, t4, t4f, base)
        + "\n"
        + report_extra(t2e, t4p, *t5, pd.read_csv(tab / "exec_times.csv")),
        encoding="utf-8",
    )
    print(f"wrote {tab}/N*.csv, {fig}/fig10-13*.png, {a.doc}")
    return 0


def gap_rule_times(design: pd.DataFrame) -> pd.Series:
    """Time from the onset until the first missing message is 2.5 T late.

    suspend_aeb: the last AEB frame precedes the blocked one by T = 10 ms; the onset is 1 ms
    before the blocked braking frame arrives. silent_perception: the onset is 1 ms before the
    blocked ObjectList batch, whose predecessor is one period older. Response times and
    execution times (sub-ms to 1 ms) are neglected here; N3 measures the exact value for three
    of these designs.
    """

    def one(r) -> float:
        net = json.loads(r["network"]) if isinstance(r["network"], str) else {}
        t = 10.0 if r["attack.type"] == "suspend_aeb" else 1e3 * net.get("obj_period", 0.05)
        return 1.5 * t + 1.0

    return design.apply(one, axis=1)


def report(t1b, t1, t1r, t2, t2o, t2a, t2r, t2f, t3, t3f, t4, t4f, base) -> str:
    vi = ATTACK_VI
    s = [
        "# Kết quả vòng kín N1–N5",
        "",
        "> Sinh tự động: `python -m canav.analysis.loop`. Không sửa tay. 30 seed mỗi ô; tỉ lệ kèm",
        "> khoảng tin cậy Wilson 95 %. Kịch bản: `src/canav/experiments/closed_loop.py`.",
        "",
        "## Không tấn công",
        md(
            pd.DataFrame(
                {
                    "km/h": t1b["v_kmh"],
                    "va chạm": [rate(r) for r in t1b.itertuples()],
                    "khoảng cách còn lại nhỏ nhất [m]": t1b["gap_min_m"],
                    "L0 trung bình [ms]": base.groupby("v_kmh")["l0_ms"].mean().to_numpy(),
                    "L0 lớn nhất [ms]": base.groupby("v_kmh")["l0_ms"].max().to_numpy(),
                    "L_max [ms]": budget_ms(t1b["v_kmh"]),
                }
            )
        ),
        "## N1. Tấn công không bị phát hiện (Hình 10)",
        md(
            pd.DataFrame(
                {
                    "tấn công": t1["attack.type"].map(vi),
                    "km/h": t1["v_kmh"],
                    "va chạm": [rate(r) for r in t1.itertuples()],
                    "v va chạm trung bình [km/h]": t1["v_impact_mean_kmh"],
                }
            )
        ),
        "### Flood không bão hòa, 60 km/h, bắt đầu 300 ms trước lúc phanh",
        md(
            pd.DataFrame(
                {
                    "gán ID": t1r["network.scheme"],
                    "tải do tấn công [%]": 135 / t1r["attack.period"] / 5e5 * 100,
                    "va chạm": [rate(r) for r in t1r.itertuples()],
                    "v va chạm trung bình [km/h]": t1r["v_impact_mean_kmh"],
                }
            )
        ),
        "## N2. Thời hạn phát hiện (Hình 11)",
        "Sai số = thời hạn mô phỏng − [L_max(v) − thời điểm tấn công]; cột cuối thêm lực cản lăn"
        f" {ROLL} m/s². Ô bị chặn trên (1500 ms) không tính sai số.",
        "",
        md(
            pd.DataFrame(
                {
                    "tấn công": t2["attack.type"].map(vi),
                    "km/h": t2["v_kmh"],
                    "L_max [ms]": budget_ms(t2["v_kmh"]),
                    "thời hạn min [ms]": t2["deadline_min_ms"],
                    "trung bình ± CI [ms]": _pm(t2),
                    "chặn trên": t2["censored"],
                    "sai số [ms]": t2["err_ms"],
                    "sai số có lực cản lăn [ms]": t2["err_roll_ms"],
                }
            )
        ),
        "### Thời điểm bắt đầu tấn công (60 km/h, chặn AEB; 0 = lúc bắt đầu phanh)",
        md(
            pd.DataFrame(
                {
                    "bắt đầu [ms]": t2o["onset_s"] * 1e3,
                    "thời hạn min [ms]": t2o["deadline_min_ms"],
                    "trung bình ± CI [ms]": _pm(t2o),
                    "chặn trên": t2o["censored"],
                }
            )
        ),
        "### Mức phanh tại chỗ khi phát hiện",
        md(
            pd.DataFrame(
                {
                    "km/h": t2a["v_kmh"],
                    "phanh [m/s²]": t2a["react_decel"],
                    "không cứu được": t2a["infeasible"],
                    "thời hạn min [ms]": t2a["deadline_min_ms"],
                    "trung bình ± CI [ms]": _pm(t2a),
                }
            )
        ),
        "### Phanh tăng dần 30 m/s³ (giả định)",
        md(
            pd.DataFrame(
                {
                    "km/h": t2r["v_kmh"],
                    "va chạm dù không tấn công": t2r["baseline_collisions"],
                    "không cứu được": t2r["infeasible"],
                    "thời hạn min [ms]": t2r["deadline_min_ms"],
                    "trung bình ± CI [ms]": _pm(t2r),
                }
            )
        ),
        "### Quét mịn quanh 60 km/h, Perception im lặng",
        "`rel_vx` có bước 0.25 m/s trên CAN nên làm tròn có thể kéo AEB sớm hoặc muộn; cột cuối là"
        " số seed mà luật thiếu frame (1.5 T + 1 ms) chậm hơn thời hạn.",
        "",
        md(
            pd.DataFrame(
                {
                    "mạng": t2f["network"],
                    "km/h": t2f["v_kmh"],
                    "L_max [ms]": budget_ms(t2f["v_kmh"]),
                    "L0 lớn nhất [ms]": t2f["l0_max_ms"],
                    "thời hạn min [ms]": t2f["deadline_min_ms"],
                    "trung bình ± CI [ms]": _pm(t2f),
                    "không kịp": [f"{r.late}/{r.runs}" for r in t2f.itertuples()],
                }
            )
        ),
        "## N3. Bộ phát hiện (Hình 12)",
        "Cửa sổ: k = 3. Độ trễ tính từ lúc bắt đầu tấn công; va chạm khi xe phanh tại chỗ lúc có"
        " cảnh báo.",
        "",
    ]
    pick = (
        (t3["detector"] == "frame")
        | (t3["detector"] == "binning")
        | ((t3["detector"] == "window") & (t3["param"] == "3"))
    )
    for net, g in t3[pick].groupby("network", sort=False):
        s += [
            f"### Mạng: {network_name(net)}",
            md(
                pd.DataFrame(
                    {
                        "tấn công": g["attack"].map(vi),
                        "km/h": g["v_kmh"],
                        "bộ phát hiện": [_det(r) for r in g.itertuples()],
                        "phát hiện": [f"{r.detected}/{r.runs}" for r in g.itertuples()],
                        "trễ trung bình [ms]": g["detect_mean_ms"],
                        "trễ lớn nhất [ms]": g["detect_max_ms"],
                        "va chạm": [rate(r) for r in g.itertuples()],
                    }
                )
            ),
        ]
    s += [
        "### Báo động giả",
        "`ideal`: SimPy; `lossy`: SimPy mất ngẫu nhiên 0.1 % frame; `vcan0`: log online trước tấn"
        " công và các log không tấn công dài 10 phút và 1 giờ. Báo động cách nhau dưới 1 s tính là"
        " một đợt (nên báo động liên tục chỉ thành một đợt, xem cột số báo động). Không có báo động"
        " giả thì ghi cận trên Poisson 95 % (3/T).",
        "",
        md(
            pd.DataFrame(
                {
                    "nguồn": t3f["source"],
                    "bộ phát hiện": [_det(r) for r in t3f.itertuples()],
                    "đợt báo động giả": t3f["false_alarms"],
                    "số báo động": t3f["raw_alarms"],
                    "thời gian [s]": t3f["duration_s"],
                    "đợt mỗi giờ": t3f["per_hour"],
                    "cận trên nếu 0": t3f["per_hour_hi_if_zero"],
                }
            )
        ),
        "## N4. Thiết kế mạng, 60 km/h (Hình 13)",
        "Cột luật 2.5 T là giá trị tính (1.5 T + 1 ms); giá trị đo trong vòng kín ở bảng N3.",
        "",
        md(
            pd.DataFrame(
                {
                    "tấn công": t4["attack.type"].map(vi),
                    "thiết kế": t4["network"],
                    "L0 trung bình [ms]": t4["l0_mean_ms"],
                    "L0 lớn nhất [ms]": t4["l0_max_ms"],
                    "thời hạn min [ms]": t4["deadline_min_ms"],
                    "trung bình ± CI [ms]": _pm(t4),
                    "luật 2.5 T [ms]": t4["gap_rule_max_ms"],
                    "kịp": [f"{r.in_time}/{r.runs}" for r in t4.itertuples()],
                }
            )
        ),
        "### Flood: một bus và hai bus",
        md(
            pd.DataFrame(
                {
                    "cấu hình": t4f["case"],
                    "km/h": t4f["v_kmh"],
                    "thời hạn min [ms]": t4f["deadline_min_ms"],
                    "trung bình ± CI [ms]": _pm(t4f),
                }
            )
        ),
    ]
    return "\n".join(s)


def report_extra(t2e, t4p, ta, tf, to, ex) -> str:
    s = [
        "## Thời gian xử lý đo được",
        "Tiến trình Python trên máy tính cá nhân, `vcan0`, 1 giờ (`scripts/measure_exec.py`),"
        " không phải vi điều khiển ô tô. Mô phỏng dùng p99 của `cycle` làm tròn lên ms.",
        "",
        md(ex, 1),
        "### Thời hạn theo tốc độ xử lý (N2 phần `exec`, 60 km/h)",
        md(
            pd.DataFrame(
                {
                    "tấn công": t2e["attack.type"].map(ATTACK_VI),
                    "hệ số thời gian xử lý": t2e["exec_scale"],
                    "L0 lớn nhất [ms]": t2e["l0_max_ms"],
                    "thời hạn min [ms]": t2e["deadline_min_ms"],
                    "trung bình ± CI [ms]": _pm(t2e),
                    "sai số [ms]": t2e["err_ms"],
                }
            )
        ),
        "### Quy tắc chu kỳ: g·T + T_v + C_P ≤ L_max(v) (N4 phần `period`)",
        "Biên ≥ 0: quy tắc cho phép. `Không kịp`: số seed mà luật thiếu frame chậm hơn thời hạn.",
        "",
        md(
            pd.DataFrame(
                {
                    "chu kỳ ObjectList [ms]": t4p["period_ms"],
                    "km/h": t4p["v_kmh"],
                    "biên của quy tắc [ms]": t4p["rule_margin_ms"],
                    "thời hạn min [ms]": t4p["deadline_min_ms"],
                    "va chạm dù không tấn công": t4p["baseline_collisions"],
                    "không kịp": [f"{r.late}/{r.runs}" for r in t4p.itertuples()],
                }
            )
        ),
        "## N5. Phanh theo cấp",
        "Mức và chính sách: `config/experiments/N5_graded.yaml`.",
        "",
        md(
            pd.DataFrame(
                {
                    "chính sách": ta["policy"],
                    "tấn công": ta["attack"].map(ATTACK_VI),
                    "km/h": ta["v_kmh"],
                    "phanh đầu tiên chậm nhất [ms]": ta["first_max_ms"],
                    "va chạm": [rate(r) for r in ta.itertuples()],
                    "v va chạm trung bình [km/h]": ta["v_impact_mean_kmh"],
                    "khoảng cách nhỏ nhất [m]": ta["gap_min_m"],
                }
            )
        ),
        "### Báo động giả khi mất frame ngẫu nhiên, 50 km/h",
        md(
            pd.DataFrame(
                {
                    "chính sách": tf["policy"],
                    "mất frame [%]": 100 * tf["loss"],
                    "thời gian [s]": tf["duration_s"],
                    "lần phanh": tf["episodes"],
                    "lần phanh mạnh": tf["full_episodes"],
                    "thời gian phanh [%]": 100 * tf["braking_share"],
                    "giảm tốc lớn nhất, trung bình các run [km/h]": tf["speed_drop_mean_kmh"],
                    "giảm tốc lớn nhất [km/h]": tf["speed_drop_max_kmh"],
                }
            )
        ),
        "### Báo động trên log vcan0 không tấn công",
        md(
            pd.DataFrame(
                {
                    "mức": to["level"],
                    "số lần": to["episodes"],
                    "thời gian [s]": to["duration_s"],
                    "mỗi giờ": to["per_hour"],
                    "cận trên nếu 0": to["per_hour_hi_if_zero"],
                }
            )
        ),
    ]
    return "\n".join(s)


def _pm(t: pd.DataFrame) -> list[str]:
    return [
        "–" if np.isnan(m) else f"{m:.1f} ± {c:.1f}"
        for m, c in zip(t["deadline_mean_ms"], t["deadline_ci_ms"], strict=True)
    ]


def _det(r) -> str:
    if r.detector == "window":
        return f"cửa sổ {r.window_ms:.0f} ms, k={r.param}"
    if r.detector == "frame":
        return f"từng frame, {r.param} lỗi E2E"
    return f"Binning α={r.param}"


if __name__ == "__main__":
    raise SystemExit(main())
