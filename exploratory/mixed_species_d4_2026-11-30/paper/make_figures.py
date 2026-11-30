"""Generate 3 publication-ready 300-DPI figures for Paper 4
(Mixed Defect Species, Calibrated Zero Floor, and Shared-Clock Timing Beacons)
directly from verified JSON results in:
  - exploratory/separated_ghost_d4_2026-11-30/results/
  - exploratory/mixed_species_d4_2026-11-30/results/
"""

import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PAPER_DIR = Path(__file__).resolve().parent
FIG_DIR = PAPER_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
REPO = PAPER_DIR.parents[2]
GHOST_RES = REPO / "exploratory" / "separated_ghost_d4_2026-11-30" / "results"
MIXED_RES = REPO / "exploratory" / "mixed_species_d4_2026-11-30" / "results"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})


def make_fig1():
    """Fig 1: (a) Separated-control calibration (framed vs raw unframed vs background-corrected unframed = 1.0000x);
              (b) Exact 9-vs-9 symmetric cancellation inside the 0.000000 pp aggregate zero."""
    g0 = json.loads((GHOST_RES / "zero_erasure_background.json").read_text())
    pen = json.loads((GHOST_RES / "Pen_sep_ghost_forensic.json").read_text())["modes"]
    ab  = json.loads((GHOST_RES / "AB_sep_ghost_forensic.json").read_text())["modes"]

    def r_true(modes, g0_map, m):
        s = modes[m]
        g = g0_map[m]
        return (s["G_AB_pp"] - g) / ((s["G_A_pp"] - g) + (s["G_B_pp"] - g))

    framed_r   = [r_true(pen, g0["Pen_d4_mid"], "framed"),   r_true(ab, g0["AB_2scar"], "framed")]
    unfr_raw_r = [pen["unframed"]["R_AB"],                   ab["unframed"]["R_AB"]]
    unfr_cor_r = [r_true(pen, g0["Pen_d4_mid"], "unframed"), r_true(ab, g0["AB_2scar"], "unframed")]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))

    # Panel (a)
    x = np.arange(2)
    w = 0.24
    ax1.axhline(1.0, color="#333333", linestyle="--", linewidth=1.0, zorder=1)
    b1 = ax1.bar(x - w, framed_r,   width=w, color="#8C6BB1", label="Framed (committed frame on)", zorder=3)
    b2 = ax1.bar(x,     unfr_raw_r, width=w, color="#E45756", label="Unframed (raw, G(∅) double-counted)", zorder=3)
    b3 = ax1.bar(x + w, unfr_cor_r, width=w, color="#2CA25F", label="Unframed + G(∅)-subtracted (calibrated)", zorder=3)
    for bars, col in ((b1, "#5B3B85"), (b2, "#A82828"), (b3, "#1B7837")):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 0.025, f"{h:.4f}×", ha="center", va="bottom", fontsize=8, fontweight="bold", color=col)
    ax1.set_xticks(x)
    ax1.set_xticklabels(["Pen_sep (q9, q11)\nPenrose, ovR12=0", "AB_sep (q12, q18)\nAB, ovR12=0"])
    ax1.set_ylim(0.5, 1.48)
    ax1.set_ylabel("Separated-Control Ratio  R_AB")
    ax1.set_title("(a) Calibrating Out the Global-Frame Ghost")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8)
    ax1.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    # Panel (b): 9-vs-9 symmetric cancellation
    zp = json.loads((MIXED_RES / "Pen_sep_per_config_zero_check.json").read_text())
    za = json.loads((MIXED_RES / "AB_sep_per_config_zero_check.json").read_text())

    pos_vals = [zp["sum_positive_pp"] * 1e4, za["sum_positive_pp"] * 1e4]
    neg_vals = [zp["sum_negative_pp"] * 1e4, za["sum_negative_pp"] * 1e4]
    net_vals = [zp["net_dG_true_pp"] * 1e4,  za["net_dG_true_pp"] * 1e4]

    ax2.axhline(0, color="#333333", linewidth=1.0, zorder=2)
    w2 = 0.28
    ax2.bar(x - w2 / 2, pos_vals, width=w2, color="#4C78A8", label="9 positive (shared_boundary_qubit)", zorder=3)
    ax2.bar(x + w2 / 2, neg_vals, width=w2, color="#F58518", label="9 negative (split_A_B)", zorder=3)
    ax2.scatter(x, net_vals, color="#1B7837", s=70, zorder=5, label="Net aggregate = 0.000000 pp")
    for xi, pv, nv in zip(x, pos_vals, neg_vals):
        ax2.text(xi - w2 / 2, pv + 0.35, f"+{pv:.2f}\n(9 cfgs)", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#2C5282")
        ax2.text(xi + w2 / 2, nv - 0.35, f"{nv:.2f}\n(9 cfgs)", ha="center", va="top", fontsize=8, fontweight="bold", color="#B85D00")
    ax2.set_xticks(x)
    ax2.set_xticklabels(["Pen_sep\n(18 / 74,306 nonzero)", "AB_sep\n(18 / 106,031 nonzero)"])
    ax2.set_ylim(-8.5, 8.8)
    ax2.set_ylabel("Per-Config Excess  (× 10⁻⁴ pp)")
    ax2.set_title("(b) Exact 9-vs.-9 Symmetric Cancellation (Net Zero)")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=8)
    ax2.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    fig.tight_layout()
    out = FIG_DIR / "fig1_two_kinds_of_zero.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def make_fig2():
    """Fig 2: (a) Pure spatial Same-Species (X_A + X_B) excess (known-t0, unframed, background-corrected)
                  highlighting Pen_touch screening (S3 miss) and cross-tiling ~+0.18 pp collision universality;
              (b) Opposite-Species (X_A + Z_B) algebraic zero at Known t0 vs positive shared-clock beacon at Unknown t0."""
    pt = json.loads((MIXED_RES / "Pen_touch_mixed_species.json").read_text())
    at = json.loads((MIXED_RES / "AB_touch_mixed_species.json").read_text())
    pc = json.loads((MIXED_RES / "Pen_coll_mixed_species.json").read_text())
    ac = json.loads((MIXED_RES / "AB_coll_mixed_species.json").read_text())

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.4))

    # Panel (a): Same-species Known-t0 ratio & absolute excess across the 5 spatial points
    # Use two clean visual groups: pure k=2 regimes (ratio R_true) + collision inset callout, OR plot R_true vs 1.00
    # Wait: plotting delta_G_true in 10^-4 pp for the 4 non-collision points + collision callout box, OR
    # even cleaner: symlog of ΔG_true (pp) with exact annotations! Actually, let's plot R_true on left for the 3 non-collision
    # regimes AND a clean bar pair for the ~+0.18 pp collisions? Even better: Panel (a) = Pure k=2 spatial R_true
    # (Pen_touch 0.884x < Sep 1.000x < AB_touch 1.027x) + annotated ~+0.18 pp collision box, OR two clean bars!
    # Let's plot all 4 measured pairs' ΔG_true on a clean broken/symlog axis? No, linear bars are WAY cleaner!
    # Let's do: Panel (a) = Known-t0 Same-Species (X+X) R_true on log scale with exact +pp labels on every bar!
    names_a = ["Pen_touch\n(0 bridges)", "Pen_sep /\nAB_sep", "AB_touch\n(2× w5)", "Pen_coll\n(d_X→2)", "AB_coll\n(d_X→2)"]
    r_vals = [
        pt["known_t0"]["same_species_XX"]["R_true"],
        1.0,
        at["known_t0"]["same_species_XX"]["R_true"],
        pc["known_t0"]["same_species_XX"]["R_true"],
        ac["known_t0"]["same_species_XX"]["R_true"],
    ]
    dg_labs = [
        f"0.884×\n(−0.0011 pp)",
        f"1.000×\n(0.0000 pp)",
        f"1.027×\n(+0.0003 pp)",
        f"+0.1816 pp\n(90.6×)",
        f"+0.1775 pp\n(13.2×)",
    ]
    cols_a = ["#E45756", "#7F7F7F", "#4C78A8", "#C43C3C", "#2C5282"]
    xa = np.arange(len(names_a))
    ax1.axhline(1.0, color="#333333", linestyle="--", linewidth=1.0, zorder=1)
    ax1.bar(xa, r_vals, width=0.56, color=cols_a, zorder=3)
    for xi, rv, lab, col in zip(xa, r_vals, dg_labs, cols_a):
        y_pos = max(rv, 1.0) * 1.16
        ax1.text(xi, y_pos, lab, ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=col)
    ax1.set_yscale("log")
    ax1.set_ylim(0.55, 280)
    ax1.set_xticks(xa)
    ax1.set_xticklabels(names_a, fontsize=8.5)
    ax1.set_ylabel("Same-Species Interaction Ratio  R_true  (log scale)")
    ax1.set_title("(a) Same-Species (X_A+X_B): Screening, Bridge, & ~+0.18 pp Collisions")
    ax1.grid(axis="y", which="both", linestyle=":", alpha=0.4, zorder=0)

    # Panel (b): Opposite-Species (X_A + Z_B) Known t0 (=0 algebraic) vs Unknown t0 (positive clock beacon)
    names_b = ["Pen_touch\n(q3, q9)", "AB_touch\n(q5, q12)", "Pen_coll\n(q4, q5)", "AB_coll\n(q10, q20)"]
    kno_cross = [0.0, 0.0, 0.0, 0.0]
    unk_cross_pct = [
        (pt["unknown_t0"]["opposite_species_XZ"]["R_cross"] - 1.0) * 100.0,
        (at["unknown_t0"]["opposite_species_XZ"]["R_cross"] - 1.0) * 100.0,
        (pc["unknown_t0"]["opposite_species_XZ"]["R_cross"] - 1.0) * 100.0,
        (ac["unknown_t0"]["opposite_species_XZ"]["R_cross"] - 1.0) * 100.0,
    ]
    unk_cross_pp = [
        pt["unknown_t0"]["opposite_species_XZ"]["dG_cross_pp"] * 1e4,
        at["unknown_t0"]["opposite_species_XZ"]["dG_cross_pp"] * 1e4,
        pc["unknown_t0"]["opposite_species_XZ"]["dG_cross_pp"] * 1e4,
        ac["unknown_t0"]["opposite_species_XZ"]["dG_cross_pp"] * 1e4,
    ]
    xb = np.arange(len(names_b))
    w = 0.34
    ax2.axhline(0.0, color="#333333", linewidth=1.0, zorder=2)
    ax2.bar(xb - w / 2, kno_cross,     width=w, color="#2CA25F", label="Known t0 (exact algebraic 0.00%)", zorder=3)
    ax2.bar(xb + w / 2, unk_cross_pct, width=w, color="#F58518", label="Unknown t0 (shared-clock beacon)", zorder=3)
    for xi, pct, pp4 in zip(xb, unk_cross_pct, unk_cross_pp):
        ax2.text(xi - w / 2, 0.12, "0.00%", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#1B7837")
        ax2.text(xi + w / 2, pct + 0.14, f"+{pct:.2f}%\n(+{pp4:.2f}e-4)", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#B85D00")
    ax2.set_xticks(xb)
    ax2.set_xticklabels(names_b, fontsize=8.8)
    ax2.set_ylim(0, 6.8)
    ax2.set_ylabel("Cross-Species Gain Shift  (R_cross − 1)  (%)")
    ax2.set_title("(b) Opposite-Species (X_A+Z_B): Algebraic Zero vs. Clock Beacon")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.2)
    ax2.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    fig.tight_layout()
    out = FIG_DIR / "fig2_species_force_matrix.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def make_fig3():
    """Fig 3: Astra's Timing-Beacon Replay:
              (a) 100% of cross-species gain comes from `thick`, literally 0 flips in `thin`;
              (b) Concrete witness histories on AB_touch (cid=934 & cid=491) showing P(t0 = true) and P(truth) before vs after B."""
    bp = json.loads((MIXED_RES / "Pen_touch_timing_beacon.json").read_text())
    ba = json.loads((MIXED_RES / "AB_touch_timing_beacon.json").read_text())

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.3), gridspec_kw={"width_ratios": [0.9, 1.25]})

    # Panel (a): d_thick vs d_thin
    x = np.arange(2)
    w = 0.32
    d_thk = [bp["delta_thick_pp"] * 1e4, ba["delta_thick_pp"] * 1e4]
    d_thn = [bp["delta_thin_pp"] * 1e4,  ba["delta_thin_pp"] * 1e4]
    ax1.bar(x - w / 2, d_thk, width=w, color="#4C78A8", label="Full Archive (thick)", zorder=3)
    ax1.bar(x + w / 2, d_thn, width=w, color="#CCCCCC", edgecolor="#666666", label="No Archive (thin: 0 flips)", zorder=3)
    ax1.text(0 - w / 2, d_thk[0] + 0.06, f"+{d_thk[0]:.2f}\n(40↑ / 35↓)", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#2C5282")
    ax1.text(1 - w / 2, d_thk[1] + 0.06, f"+{d_thk[1]:.2f}\n(49↑ / 24↓)", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#2C5282")
    for xi in x:
        ax1.text(xi + w / 2, 0.06, "0.00\n(0 flips)", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#555555")
    ax1.set_xticks(x)
    ax1.set_xticklabels(["Pen_touch\n(q3, q9)", "AB_touch\n(q5, q12)"])
    ax1.set_ylim(0, 2.55)
    ax1.set_ylabel("Credit Shift from B's Clock  (× 10⁻⁴ pp)")
    ax1.set_title("(a) Only Full Archive Reads B's Timing Beacon")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.2)
    ax1.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    # Panel (b): Concrete witness histories cid=934 (true onset=2) and cid=491 (true onset=1) on AB_touch
    w934 = next(w for w in ba["witnesses"]["thick"] if w["cid"] == 934)
    w491 = next(w for w in ba["witnesses"]["thick"] if w["cid"] == 491)

    cats = [
        "cid=934 (t0=2)\nP(t0 = 2)",
        "cid=934 (t0=2)\nP(true logical)",
        "cid=491 (t0=1)\nP(t0 = 1)",
        "cid=491 (t0=1)\nP(true logical)",
    ]
    before_vals = [
        w934["before_B"]["P_t0_eq_2"],
        w934["before_B"]["p0"],   # truth=0
        w491["before_B"]["P_t0_eq_1"],
        w491["before_B"]["p1"],   # truth=1
    ]
    after_vals = [
        w934["after_B"]["P_t0_eq_2"],
        w934["after_B"]["p0"],
        w491["after_B"]["P_t0_eq_1"],
        w491["after_B"]["p1"],
    ]
    xb = np.arange(len(cats))
    w2 = 0.34
    ax2.axhline(0.5, color="#888888", linestyle="--", linewidth=0.9, label="Decision threshold (0.50)", zorder=1)
    ax2.bar(xb - w2 / 2, before_vals, width=w2, color="#E45756", label="Before B (X_A alone)", zorder=3)
    ax2.bar(xb + w2 / 2, after_vals,  width=w2, color="#2CA25F", label="After B (X_A + Z_B)", zorder=3)
    for xi, bv, av in zip(xb, before_vals, after_vals):
        ax2.text(xi - w2 / 2, bv + 0.02, f"{bv:.3f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#A82828")
        ax2.text(xi + w2 / 2, av + 0.02, f"{av:.3f}", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#1B7837")
    ax2.axvline(1.5, color="#CCCCCC", linestyle="-", linewidth=1.0, zorder=1)
    ax2.set_xticks(xb)
    ax2.set_xticklabels(cats, fontsize=8.3)
    ax2.set_ylim(0, 1.15)
    ax2.set_ylabel("Posterior Probability")
    ax2.set_title("(b) Concrete Witnesses on AB_touch: B's 1,000:1 Clock Clue Flips A")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8)
    ax2.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    fig.tight_layout()
    out = FIG_DIR / "fig3_timing_beacon_witness.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
