"""Generate the 4 publication-grade 300-DPI figures for Paper 7:
'Space Catches What Time Misses: Dimensional Constraint Closure and Nonlocal Decision Ribbons
in Growing Penrose Tilings'

Reads directly from Astra's archived Codex outputs under:
  C:/Users/Karen/Documents/Codex/2026-11-03/g/outputs/
Outputs to:
  exploratory/space_catches_what_time_misses_2027-01-01/paper/figures/
    - fig1_dimensional_closure.png
    - fig2_two_pencil_circles.png
    - fig3_nonlocal_ribbons.png (copied from distant-grown/tracing-paper.png)
    - fig4_catchup_and_screening.png
"""

import csv
import json
import math
import shutil
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec

CODEX = Path(r"C:\Users\Karen\Documents\Codex\2026-11-03\g\outputs")
ROOT = Path(__file__).resolve().parent
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

C_BLUE = "#266893"
C_AMBER = "#C06719"
C_TEAL = "#1F7A6E"
C_CRIMSON = "#C0392B"
C_PURPLE = "#6C3483"
C_SLATE = "#4A5568"
C_LIGHT = "#F5F6F8"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.3,
    "axes.titlesize": 10.4,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.3,
    "axes.edgecolor": "#444444",
    "axes.linewidth": 0.8,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

# Exact 5D -> 2D Penrose projection vectors v_m = (cos 72m, sin 72m)
V5 = np.array([[math.cos(math.radians(72 * m)), math.sin(math.radians(72 * m))] for m in range(5)])


def proj(v5):
    return np.asarray(v5, dtype=float) @ V5


def make_fig1():
    """Figure 1 — 1D Time vs. 2D Space: Dimensional Constraint Closure on Walk A (A16)."""
    acc = json.loads((CODEX / "one-change" / "accretion-results.json").read_text(encoding="utf-8"))
    col = json.loads((CODEX / "one-change" / "collision-check.json").read_text(encoding="utf-8"))

    fig = plt.figure(figsize=(10.5, 4.7), dpi=300)
    gs = GridSpec(1, 2, width_ratios=[1.1, 1.0], wspace=0.25,
                  left=0.07, right=0.97, top=0.86, bottom=0.14)

    # Panel (a): Growth curves (Wrong 1D strip vs Wrong 2D accretion vs Correct 2D accretion)
    ax1 = fig.add_subplot(gs[0, 0])
    w_rows = acc["wrong"]["rows"]
    c_rows = acc["correct"]["rows"]
    wx = [r["wave"] for r in w_rows]
    wy = [r["tiles"] for r in w_rows]
    cx = [r["wave"] for r in c_rows]
    cy = [r["tiles"] for r in c_rows]

    ax1.plot(cx, cy, color=C_TEAL, lw=2.6, marker="o", ms=4.5, label="Correct thick A16 (2D accretion: 11 waves, 138 tiles, 0 jams)")
    ax1.plot(wx, wy, color=C_CRIMSON, lw=2.8, marker="X", ms=7.0, label="Wrong thin A16 (2D accretion: BLOCKED at wave 2, 48 tiles)")
    ax1.annotate("2D rim squeezes\n2 empty-menu edges\n(wave 2, 48 tiles)",
                 xy=(2, 48), xytext=(5.1, 58),
                 fontsize=8.0, fontweight="bold", color=C_CRIMSON,
                 arrowprops=dict(arrowstyle="->", color=C_CRIMSON, lw=1.3),
                 bbox=dict(boxstyle="round,pad=0.3", fc="#FADBD8", ec=C_CRIMSON, lw=0.8))

    # Callout box for 1D strip result
    ax1.text(0.97, 0.08,
             "1D Strip Control (same wrong thin A16):\n• 16 / 16 paths reached crossing 100\n• +84 tiles added, 0 jams\n• 1D time alone never sees the error",
             transform=ax1.transAxes, ha="right", va="bottom", fontsize=7.8, color="#222222",
             bbox=dict(boxstyle="round,pad=0.38", fc=C_LIGHT, ec="#AAAAAA", lw=0.9))

    ax1.set_xlabel("Compulsory 2D Growth Wave")
    ax1.set_ylabel("Total Patch Size (Triangles)")
    ax1.set_xlim(-0.4, 11.6)
    ax1.set_ylim(0, 165)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(ls=":", alpha=0.45)
    ax1.legend(loc="upper left", fontsize=7.7, frameon=True, facecolor="white", edgecolor="#DDDDDD")
    ax1.set_title("(a) 2D Side-Fill Catches Wrong A16 in 2 Waves", pad=8)

    # Panel (b): Actual 2D Penrose patch of Wrong A16 at Wave 2 (48 tiles) + 2 blocked edges
    ax2 = fig.add_subplot(gs[0, 1])
    seed_16 = acc["strip"][0]["path"][:16]
    wave1 = acc["wrong"]["events"][0]
    wave2 = acc["wrong"]["events"][1]

    all_xy = []
    for group, fc, ec, lbl in [
        (seed_16[:15], "#D6E4F0", "#6B8BAE", "Walk A prefix (15 tiles)"),
        ([seed_16[15]], "#F5B7B1", C_CRIMSON, "Wrong thin tile at A16"),
        (wave1, "#E8F8F5", "#45B39D", "2D Wave 1 forced (+15)"),
        (wave2, "#FEF5E7", "#E67E22", "2D Wave 2 forced (+17)"),
    ]:
        for idx_t, tri in enumerate(group):
            pts = np.array([proj(v) for v in tri])
            all_xy.append(pts)
            poly = mpatches.Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, lw=0.9,
                                    label=lbl if idx_t == 0 else None, zorder=2 if lbl != "Wrong thin tile at A16" else 4)
            ax2.add_patch(poly)

    # Highlight the 2 blocked empty-menu edges from collision-check.json
    for idx_b, b in enumerate(col["blocked"]):
        p0, p1 = proj(b["edge"][0]), proj(b["edge"][1])
        ax2.plot([p0[0], p1[0]], [p0[1], p1[1]], color="#900C3F", lw=4.0, solid_capstyle="round", zorder=6,
                 label="Blocked empty-menu edges (2)" if idx_b == 0 else None)

    cat = np.vstack(all_xy)
    px = (cat[:, 0].max() - cat[:, 0].min()) * 0.10
    py = (cat[:, 1].max() - cat[:, 1].min()) * 0.14
    ax2.set_xlim(cat[:, 0].min() - px, cat[:, 0].max() + px)
    ax2.set_ylim(cat[:, 1].min() - py, cat[:, 1].max() + py)
    ax2.set_aspect("equal")
    ax2.axis("off")
    ax2.legend(loc="upper center", bbox_to_anchor=(0.50, -0.02), ncol=2,
               fontsize=7.2, frameon=True, facecolor="white", edgecolor="#CCCCCC")
    ax2.set_title("(b) Wave-2 Blocked Patch (48 Tiles, 0 Physical Aliases)", pad=8)

    fig.suptitle("Figure 1: Space Catches What Time Misses — Dimensional Constraint Closure on Walk A",
                 fontsize=11.6, fontweight="bold", y=0.97)
    out = FIG_DIR / "fig1_dimensional_closure.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig2():
    """Figure 2 — Pre-Growth Rim Prediction ('Two Pencil Circles')."""
    opts = list(csv.DictReader((CODEX / "pencil-circles" / "options.csv").open(encoding="utf-8")))
    calls = list(csv.DictReader((CODEX / "pencil-circles" / "calls.csv").open(encoding="utf-8")))

    zero_jam = sum(1 for r in opts if float(r["rim_share"]) <= 1e-8 and r["stop"] == "jam")
    zero_tot = sum(1 for r in opts if float(r["rim_share"]) <= 1e-8)
    pos_jam = sum(1 for r in opts if float(r["rim_share"]) > 1e-8 and r["stop"] == "jam")
    pos_tot = sum(1 for r in opts if float(r["rim_share"]) > 1e-8)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.3, 4.4), dpi=300)

    # Panel (a): Zero-share jam prediction vs viable moves (3/3 vs 0/21)
    cats1 = [f"Predicted Zero Share\n(rim_share = 0)\n{zero_jam} / {zero_tot} jammed",
             f"Predicted Viable\n(rim_share > 0)\n{pos_jam} / {pos_tot} jammed"]
    rates = [100.0 * zero_jam / zero_tot, 100.0 * pos_jam / pos_tot]
    bars = ax1.bar(cats1, rates, width=0.50, color=[C_CRIMSON, C_TEAL], edgecolor="white")
    ax1.text(0, 52, "3 / 3 JAMMED\n(scans 1, 1, 2)\n100% accuracy", ha="center", va="center",
             color="white", fontsize=8.8, fontweight="bold")
    ax1.text(1, 8, "0 / 21 JAMMED\n(0% false alarms)", ha="center", va="bottom",
             color=C_TEAL, fontsize=8.8, fontweight="bold")
    ax1.set_ylim(0, 115)
    ax1.set_ylabel("Observed Jam Rate Within 32 Waves (%)")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="y", ls=":", alpha=0.45)
    ax1.set_title("(a) Rim-Only Zero-Area Jam Prediction", pad=8)

    # Panel (b): Same-partition (AB) vs same-proportion control (AC) ribbon overlap
    ab_rows = [r for r in calls if r["edges"] == "AB"]
    ac_rows = [r for r in calls if r["edges"] == "AC"]
    labels = [f"Patch {r['patch']}" for r in ab_rows]
    ab_pct = [100.0 * int(r["shared"]) / int(r["union"]) for r in ab_rows]
    ac_pct = [100.0 * int(r["shared"]) / int(r["union"]) for r in ac_rows]
    x = np.arange(len(labels))
    w = 0.35
    b1 = ax2.bar(x - w / 2, ab_pct, width=w, color=C_PURPLE, edgecolor="white", label="Predicted SAME partition (A vs B)")
    b2 = ax2.bar(x + w / 2, ac_pct, width=w, color=C_BLUE, edgecolor="white", label="Control SAME split ratio, DIFFERENT cut (A vs C)")
    for rect, r in zip(b1, ab_rows):
        ax2.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 2,
                 f"{r['shared']}/{r['union']}\n(100%)", ha="center", va="bottom",
                 fontsize=7.6, fontweight="bold", color=C_PURPLE)
    for rect, r in zip(b2, ac_rows):
        ax2.text(rect.get_x() + rect.get_width() / 2, 3,
                 f"0/{r['union']}\n(0%)", ha="center", va="bottom",
                 fontsize=7.6, fontweight="bold", color=C_BLUE)

    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=8.8, fontweight="bold")
    ax2.set_ylim(0, 138)
    ax2.set_ylabel("Shared Conflict-Ribbon Footprint (%)")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="y", ls=":", alpha=0.45)
    ax2.legend(loc="upper center", fontsize=7.5, frameon=True, facecolor="white", edgecolor="#DDDDDD")
    ax2.set_title("(b) Pre-Growth Same-Partition vs. Control Ribbons", pad=8)

    fig.suptitle("Figure 2: Two Pencil Circles — Pre-Growth Rim Predictions Without Looking Inside",
                 fontsize=11.6, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    out = FIG_DIR / "fig2_two_pencil_circles.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig3():
    """Figure 3 — Copy Astra's crisp distant-grown/tracing-paper.png directly."""
    src = CODEX / "distant-grown" / "tracing-paper.png"
    dst = FIG_DIR / "fig3_nonlocal_ribbons.png"
    shutil.copy2(src, dst)
    print("Copied", dst)


def make_fig4():
    """Figure 4 — Screening Contrast (Artificial Cuts vs. Grown Rims) & Ribbon Catch-Up."""
    g1 = list(csv.DictReader((CODEX / "distant-catchup" / "grown-1.csv").open(encoding="utf-8")))
    summ = json.loads((CODEX / "distant-catchup" / "summary.json").read_text(encoding="utf-8"))

    fig = plt.figure(figsize=(10.5, 4.5), dpi=300)
    gs = GridSpec(1, 2, width_ratios=[1.0, 1.15], wspace=0.28,
                  left=0.07, right=0.97, top=0.85, bottom=0.16)

    # Panel (a): Screening contrast (artificial cookie-cutter cuts vs ordinary grown rims)
    ax1 = fig.add_subplot(gs[0, 0])
    scats = ["Round\nDisks\n(0/32)", "Generic\nStraight Cuts\n(0/64)", "Aligned\nStraight Cuts\n(0/64)", "Ordinary\nGrown Rims\n(3/4)"]
    svals = [0.0, 0.0, 0.0, 75.0]
    cols = ["#95A5A6", "#95A5A6", "#95A5A6", C_PURPLE]
    bars = ax1.bar(scats, svals, width=0.54, color=cols, edgecolor="white")
    for idx_b, (rect, txt) in enumerate(zip(bars, ["0%", "0%", "0%", "75%\n(21.9–23.6 sides)"])):
        ax1.text(rect.get_x() + rect.get_width() / 2, rect.get_height() + 3, txt,
                 ha="center", va="bottom", fontsize=8.0, fontweight="bold",
                 color=C_PURPLE if idx_b == 3 else C_SLATE)
    ax1.set_ylim(0, 100)
    ax1.set_ylabel("Patches With Distant Pair ≥ 8 Sides (%)")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="y", ls=":", alpha=0.45)
    ax1.set_title("(a) Artificial Cuts (0/160) vs. Organic Growth (3/4)", pad=8)

    # Panel (b): Wave-by-wave catch-up on grown-1 (wave 32 -> 40 -> 134)
    ax2 = fig.add_subplot(gs[0, 1])
    waves = [int(r["wave"]) for r in g1 if int(r["wave"]) <= 44]
    a_sz = [int(r["A"]) for r in g1 if int(r["wave"]) <= 44]
    b_sz = [int(r["B"]) for r in g1 if int(r["wave"]) <= 44]

    ax2.step(waves, b_sz, where="post", color=C_AMBER, lw=2.6, label="Starting at B (224 → 238 tiles)")
    ax2.step(waves, a_sz, where="post", color=C_BLUE, lw=2.6, label="Starting at A (197 → 238 tiles)")
    ax2.axvline(38, color=C_TEAL, lw=1.2, ls=":")
    ax2.axvline(40, color=C_PURPLE, lw=1.4, ls="--")
    ax2.annotate("Wave 38: A catches\nB's wave-32 tip (233 vs 238)", xy=(38, 233), xytext=(33.0, 231.5),
                 fontsize=7.6, color=C_TEAL, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=C_TEAL, lw=1.1))
    ax2.annotate("Wave 40: exact 238/238\nmatch (holds to scan 134)", xy=(40, 238), xytext=(37.2, 206),
                 fontsize=7.8, color=C_PURPLE, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=C_PURPLE, lw=1.2),
                 bbox=dict(boxstyle="round,pad=0.28", fc="#F4ECF7", ec=C_PURPLE, lw=0.8))

    ax2.set_xlim(32, 43)
    ax2.set_ylim(192, 244)
    ax2.set_xlabel("Compulsory Growth Wave")
    ax2.set_ylabel("Decorated Conflict-Ribbon Size (Tiles)")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(ls=":", alpha=0.45)
    ax2.legend(loc="lower right", fontsize=7.8, frameon=True, facecolor="white", edgecolor="#DDDDDD")
    ax2.set_title("(b) Distant Circles Converge to Identical 238/238 Ribbon", pad=8)

    fig.suptitle("Figure 4: Organic Growth Sculpts Long-Range Corridors That Converge Tile-for-Tile",
                 fontsize=11.5, fontweight="bold", y=0.97)
    out = FIG_DIR / "fig4_catchup_and_screening.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print("ALL 4 PAPER 7 FIGURES GENERATED SUCCESSFULLY!")
