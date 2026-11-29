"""Generate 3 publication-ready 300-DPI figures for Paper 3 (Combined d=3->4 Lightcone + Two-Scar + Known-t0)
directly from the verified JSON outputs in:
  - exploratory/scale_ladder_d4_2026-11-27/results/
  - exploratory/two_scar_lightcone_d4_2026-11-28/results/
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
D4_RES = REPO / "exploratory" / "scale_ladder_d4_2026-11-27" / "results"
TWO_RES = REPO / "exploratory" / "two_scar_lightcone_d4_2026-11-28" / "results"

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
    """Fig 1: (a) Radial Z-face lightcone closure across all four d=(4,4) sites vs d=3 Ring-1 band;
              (b) Exact k=2 forensic tug-of-war on Pen_d4_ear (-14.6%) vs AB_d4_ear (-0.3%)."""
    sites = ["AB_d4_mid", "AB_d4_ear", "Pen_d4_mid", "Pen_d4_ear"]
    labels = ["AB MidYard\n(n=26)", "AB CornerEar\n(n=28)", "Pen MidYard\n(n=26)", "Pen CornerEar\n(n=26)"]
    r1, r2, r3 = [], [], []
    for s in sites:
        d = json.loads((D4_RES / f"{s}_ring2_forensic.json").read_text())
        rad = d["radial_ladder"]
        r1.append(rad["ring1"]["pct_of_full"])
        r2.append(rad["ring2_z"]["pct_of_full"])
        r3.append(rad["ring3_z"]["pct_of_full"])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Panel (a)
    x = np.arange(len(sites))
    w = 0.25
    ax1.axhspan(97.3, 99.7, color="#d9e8f5", alpha=0.75, zorder=0, label="d=3 Ring-1 band (97.3–99.7%)")
    b1 = ax1.bar(x - w, r1, width=w, color="#4C78A8", label="d=4 Ring 1 (4 checks)", zorder=3)
    b2 = ax1.bar(x,     r2, width=w, color="#F58518", label="d=4 Ring 1+2 Z (7–9 checks)", zorder=3)
    b3 = ax1.bar(x + w, r3, width=w, color="#54A24B", label="d=4 Ring 1–3 Z (10–14 checks)", zorder=3)
    for bars in (b1, b2):
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 1.3, f"{h:.1f}%", ha="center", va="bottom", fontsize=7.8, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylim(0, 113)
    ax1.set_ylabel("Archive Gain Recovered (% of Full Thick)")
    ax1.set_title("(a) Memory Lightcone Steps Out One Z-Face Ring (d=3 → d=4)")
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92)
    ax1.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    # Panel (b): Pen_d4_ear vs AB_d4_ear forensic decomposition
    pen_f = json.loads((D4_RES / "Pen_d4_ear_ring2_forensic.json").read_text())["forensic"]
    ab_f = json.loads((D4_RES / "AB_d4_ear_ring2_forensic.json").read_text())["forensic"]

    def mode_pct(f, pat):
        for m in f["modes"]:
            if m["pattern_intact_bulk_bnd_neither"] == pat:
                return m["pct_of_full"]
        return 0.0

    cats = [
        "Ear-only misleads\n[1,1,0,1]",
        "Bulk-only misleads\n[1,0,1,1]",
        "AND-gate pair\n[1,0,0,0]",
        "OR-gate backup\n[1,1,1,0]",
        "Both-overconstr.\n[0,1,1,1]",
        "Net I\n(all k=2)",
    ]
    pen_vals = [
        mode_pct(pen_f, [1.0, 1.0, 0.0, 1.0]),
        mode_pct(pen_f, [1.0, 0.0, 1.0, 1.0]),
        mode_pct(pen_f, [1.0, 0.0, 0.0, 0.0]),
        mode_pct(pen_f, [1.0, 1.0, 1.0, 0.0]),
        mode_pct(pen_f, [0.0, 1.0, 1.0, 1.0]),
        pen_f["I_pct_of_full"],
    ]
    ab_vals = [
        mode_pct(ab_f, [1.0, 1.0, 0.0, 1.0]),
        mode_pct(ab_f, [1.0, 0.0, 1.0, 1.0]),
        mode_pct(ab_f, [1.0, 0.0, 0.0, 0.0]),
        mode_pct(ab_f, [1.0, 1.0, 1.0, 0.0]),
        mode_pct(ab_f, [0.0, 1.0, 1.0, 1.0]),
        ab_f["I_pct_of_full"],
    ]

    y = np.arange(len(cats))
    h = 0.36
    ax2.axvline(0, color="#333333", linewidth=0.9, zorder=2)
    ax2.axhline(4.5, color="#888888", linestyle="--", linewidth=0.8, zorder=1)
    ax2.barh(y - h / 2, pen_vals, height=h, color="#E45756", label="Pen_d4_ear (Net I = −14.6%)", zorder=3)
    ax2.barh(y + h / 2, ab_vals,  height=h, color="#4C78A8", label="AB_d4_ear (Net I = −0.3%)", zorder=3)
    for yi, pv, av in zip(y, pen_vals, ab_vals):
        ax2.text(pv + (0.6 if pv >= 0 else -0.6), yi - h / 2, f"{pv:+.1f}%", va="center", ha="left" if pv >= 0 else "right", fontsize=7.6, color="#A82828", fontweight="bold")
        ax2.text(av + (0.6 if av >= 0 else -0.6), yi + h / 2, f"{av:+.1f}%", va="center", ha="left" if av >= 0 else "right", fontsize=7.6, color="#2C5282", fontweight="bold")
    ax2.set_yticks(y)
    ax2.set_yticklabels(cats)
    ax2.invert_yaxis()
    ax2.set_xlim(-27, 22)
    ax2.set_xlabel("Contribution to Paired Interaction I (% of Full Gain)")
    ax2.set_title("(b) Exact k=2 Synergy–Redundancy Tug-of-War")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92)
    ax2.grid(axis="x", linestyle=":", alpha=0.45, zorder=0)

    fig.tight_layout()
    out = FIG_DIR / "fig1_d4_lightcone_and_forensics.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def make_fig2():
    """Fig 2: Two-scar 3-regime interaction across Pen_d4_mid and AB_2scar:
              (a) Super-additivity ratio R_AB (log scale) across Separated, Lightcone-Touching, Same-Route Collision;
              (b) Union Ring-1 -> Ring-2 recovery showing R1 jump on Touching and snap-back to 98% on Collision."""
    pairs_pen = [("Pen_sep", 9, 11), ("Pen_touch", 3, 9), ("Pen_coll", 4, 5)]
    pairs_ab  = [("AB_sep", 12, 18), ("AB_touch", 5, 12), ("AB_coll", 10, 20)]

    def load_metrics(patch, plist):
        ratios, r1s, r2s = [], [], []
        for pname, qa, qb in plist:
            pr = json.loads((TWO_RES / f"{pname}_result.json").read_text())
            sa = json.loads((TWO_RES / f"{patch}_single_q{qa}.json").read_text())
            sb = json.loads((TWO_RES / f"{patch}_single_q{qb}.json").read_text())
            ratios.append(pr["full_gain_pp"] / (sa["full_gain_pp"] + sb["full_gain_pp"]))
            r1s.append(pr["ring1_pct_of_full"])
            r2s.append(pr["ring2_z_pct_of_full"])
        return ratios, r1s, r2s

    pen_r, pen_r1, pen_r2 = load_metrics("Pen_d4_mid", pairs_pen)
    ab_r,  ab_r1,  ab_r2  = load_metrics("AB_2scar",   pairs_ab)

    regimes = ["1. Separated Control\n(ovR12=0, d_X=3)", "2. Lightcone-Touching\n(ovR12=3, d_X=3)", "3. Same-Route Collision\n(ovR1=1, d_X=2)"]
    x = np.arange(3)
    w = 0.34

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))

    # Panel (a): R_AB on log scale
    ax1.axhline(1.0, color="#444444", linestyle="--", linewidth=1.0, label="Additive baseline (R_AB = 1.00×)", zorder=1)
    bp = ax1.bar(x - w / 2, pen_r, width=w, color="#E45756", label="Penrose (Pen_d4_mid, n=26)", zorder=3)
    ba = ax1.bar(x + w / 2, ab_r,  width=w, color="#4C78A8", label="Ammann–Beenker (AB_2scar, n=31)", zorder=3)
    for bar, val in zip(bp, pen_r):
        ax1.text(bar.get_x() + bar.get_width() / 2, val * 1.08, f"{val:.2f}×", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#A82828")
    for bar, val in zip(ba, ab_r):
        ax1.text(bar.get_x() + bar.get_width() / 2, val * 1.08, f"{val:.2f}×", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#2C5282")
    ax1.set_yscale("log")
    ax1.set_ylim(0.85, 22)
    ax1.set_xticks(x)
    ax1.set_xticklabels(regimes)
    ax1.set_ylabel("Interaction Ratio  R_AB = G(A,B) / [G(A)+G(B)]")
    ax1.set_title("(a) Two-Scar Super-Additivity Across Three Regimes")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(axis="y", which="both", linestyle=":", alpha=0.4, zorder=0)

    # Panel (b): Union Ring-1 vs Ring-2 recovery
    w2 = 0.19
    ax2.bar(x - 1.5 * w2, pen_r1, width=w2, color="#E45756", alpha=0.65, label="Penrose Ring-1 Union", zorder=3)
    ax2.bar(x - 0.5 * w2, pen_r2, width=w2, color="#E45756", label="Penrose Ring-2 Union", zorder=3)
    ax2.bar(x + 0.5 * w2, ab_r1,  width=w2, color="#4C78A8", alpha=0.65, label="AB Ring-1 Union", zorder=3)
    ax2.bar(x + 1.5 * w2, ab_r2,  width=w2, color="#4C78A8", label="AB Ring-2 Union", zorder=3)
    for xi, pr1, ar1 in zip(x, pen_r1, ab_r1):
        ax2.text(xi - 1.5 * w2, pr1 + 1.5, f"{pr1:.1f}%", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#A82828")
        ax2.text(xi + 0.5 * w2, ar1 + 1.5, f"{ar1:.1f}%", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#2C5282")
    ax2.set_ylim(0, 114)
    ax2.set_xticks(x)
    ax2.set_xticklabels(regimes)
    ax2.set_ylabel("Union Recovery (% of Full Two-Scar Gain)")
    ax2.set_title("(b) Union Lightcone Closure: R1 Jump & Collision Snap-Back")
    ax2.legend(loc="lower right", ncol=2, frameon=True, framealpha=0.92, fontsize=8)
    ax2.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    fig.tight_layout()
    out = FIG_DIR / "fig2_two_scar_three_regimes.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def make_fig3():
    """Fig 3: Astra's Known-t0 Ablation:
              (a) Unknown t0 vs Known t0 interaction ratio R_AB across the 4 pure-k=2 pairs;
              (b) Stacked decomposition of excess ΔG_AB into universal ~0.00028 pp shared-clock floor vs surviving spatial/bridge residual."""
    pairs = [
        ("Pen_sep",   "Pen_d4_mid", 9, 11, "Pen_sep\n(0 bridges)"),
        ("Pen_touch", "Pen_d4_mid", 3, 9,  "Pen_touch\n(0 bridges)"),
        ("AB_sep",    "AB_2scar",  12, 18, "AB_sep\n(0 bridges)"),
        ("AB_touch",  "AB_2scar",   5, 12, "AB_touch\n(2× w5 bridges)"),
    ]
    u_r, k_r, clk_slice, resid = [], [], [], []
    labels = []
    for pname, patch, qa, qb, lab in pairs:
        labels.append(lab)
        up = json.loads((TWO_RES / f"{pname}_result.json").read_text())
        ua = json.loads((TWO_RES / f"{patch}_single_q{qa}.json").read_text())
        ub = json.loads((TWO_RES / f"{patch}_single_q{qb}.json").read_text())
        u_sum = ua["full_gain_pp"] + ub["full_gain_pp"]
        u_dg = up["full_gain_pp"] - u_sum
        u_r.append(up["full_gain_pp"] / u_sum)

        kp = json.loads((TWO_RES / f"{pname}_known_t0_result.json").read_text())
        ka = json.loads((TWO_RES / f"{patch}_single_q{qa}_known_t0.json").read_text())
        kb = json.loads((TWO_RES / f"{patch}_single_q{qb}_known_t0.json").read_text())
        k_sum = ka["full_gain_pp"] + kb["full_gain_pp"]
        k_dg = kp["full_gain_pp"] - k_sum
        k_r.append(kp["full_gain_pp"] / k_sum)

        clk_slice.append((u_dg - k_dg) * 1e4)   # in units of 10^-4 pp
        resid.append(k_dg * 1e4)

    x = np.arange(len(pairs))
    w = 0.34
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))

    # Panel (a)
    ax1.axhline(1.0, color="#444444", linestyle="--", linewidth=1.0, zorder=1)
    b1 = ax1.bar(x - w / 2, u_r, width=w, color="#8C6BB1", label="Unknown onset t0", zorder=3)
    b2 = ax1.bar(x + w / 2, k_r, width=w, color="#2CA25F", label="Known onset t0 (revealed)", zorder=3)
    for bar, val in zip(b1, u_r):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 0.015, f"{val:.3f}×", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#5B3B85")
    for bar, val in zip(b2, k_r):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 0.015, f"{val:.3f}×", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#1B7837")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylim(0.92, 1.72)
    ax1.set_ylabel("Interaction Ratio  R_AB")
    ax1.set_title("(a) Known-t0 Ablation: Timing Link vs. Bridge Residual")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax1.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    # Panel (b): Stacked bar in 10^-4 pp
    ax2.bar(x, clk_slice, width=0.52, color="#F58518", label="Removed by revealing t0 (Shared-Clock Floor)", zorder=3)
    ax2.bar(x, resid, bottom=clk_slice, width=0.52, color="#2CA25F", label="Surviving Known-t0 Residual (Spatial / Bridge)", zorder=3)
    for xi, c, r in zip(x, clk_slice, resid):
        ax2.text(xi, c / 2, f"{c:.2f}", ha="center", va="center", fontsize=8, fontweight="bold", color="white")
        tot = c + r
        pct_surv = 100.0 * r / tot
        ax2.text(xi, tot + 0.9, f"{r:.2f}\n({pct_surv:.0f}% surv.)", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#1B7837")
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylim(0, 42)
    ax2.set_ylabel("Two-Scar Excess  ΔG_AB  (× 10⁻⁴ pp)")
    ax2.set_title("(b) Universal ~2.8 × 10⁻⁴ pp Clock Floor vs. Spatial Residual")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.grid(axis="y", linestyle=":", alpha=0.45, zorder=0)

    fig.tight_layout()
    out = FIG_DIR / "fig3_known_t0_ablation.png"
    fig.savefig(out, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
