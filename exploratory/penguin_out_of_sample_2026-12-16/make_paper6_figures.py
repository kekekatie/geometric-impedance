"""Generate 4 publication-grade 300-DPI figures for Paper 6:
'When Space Becomes a Clock: Finite-Speed Causality and Head-On Constraint Collisions
in Growing Penrose Tilings'

Outputs to exploratory/penguin_out_of_sample_2026-12-16/paper/figures/:
  - fig1_delayed_news.png
  - fig2_domino_relay.png
  - fig3_half_speed_staircase.png
  - fig4_space_as_a_clock.png
"""

import json
import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

C_BLUE = "#2B5B84"
C_BLUE_LT = "#D6E4F0"
C_TEAL = "#1F7A6E"
C_TEAL_LT = "#D1F0EB"
C_AMBER = "#D97724"
C_AMBER_LT = "#FCE8D5"
C_CRIMSON = "#C0392B"
C_CRIMSON_LT = "#FADBD8"
C_SLATE = "#4A5568"
C_LIGHT = "#F7F8FA"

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


def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def make_fig1():
    """Figure 1 — The Delayed News: Global 5D Window Loss vs. Local Jam Arrival."""
    fig, ax = plt.subplots(figsize=(10.2, 4.4), dpi=300)

    # Two horizontal causal timelines: World 7 (Astra) and World 1B (Out-of-sample)
    # Use relative steps after window-loss fork (0 .. 45)
    y_w7_e, y_w7_p = 2.6, 1.85
    y_1b_e, y_1b_p = 0.75, 0.0

    # World 7 Empty: 0 -> 43 (jam)
    ax.plot([0, 43], [y_w7_e, y_w7_e], color=C_CRIMSON, lw=4.5, solid_capstyle="round", zorder=3)
    ax.scatter([0], [y_w7_e], s=95, color=C_CRIMSON, zorder=5)
    ax.scatter([43], [y_w7_e], s=120, marker="X", color=C_CRIMSON, zorder=6)
    ax.text(21.5, y_w7_e + 0.16, "43 forced batches (+1,543 locally legal triangles) before local jam",
            ha="center", va="bottom", fontsize=8.3, color=C_CRIMSON, fontweight="bold")
    ax.text(44.2, y_w7_e, "JAM (+43)", ha="left", va="center", fontsize=8.3, color=C_CRIMSON, fontweight="bold")

    # World 7 Pos control: 0 -> 17 (guess) -> continues
    ax.plot([0, 17], [y_w7_p, y_w7_p], color=C_TEAL, lw=3.2, zorder=3)
    ax.plot([17, 45], [y_w7_p, y_w7_p], color=C_TEAL, lw=2.2, ls="--", zorder=3)
    ax.scatter([0], [y_w7_p], s=80, color=C_TEAL, zorder=5)
    ax.scatter([17], [y_w7_p], s=85, marker="D", color=C_TEAL, zorder=6)
    ax.text(17, y_w7_p - 0.18, "free choice (+17)\nwindow positive", ha="center", va="top",
            fontsize=7.7, color=C_TEAL, fontweight="bold")

    # World 1B Empty: 0 -> 25 (jam)
    ax.plot([0, 25], [y_1b_e, y_1b_e], color=C_AMBER, lw=4.5, solid_capstyle="round", zorder=3)
    ax.scatter([0], [y_1b_e], s=95, color=C_AMBER, zorder=5)
    ax.scatter([25], [y_1b_e], s=120, marker="X", color=C_AMBER, zorder=6)
    ax.text(12.5, y_1b_e + 0.16, "25 forced batches before local jam",
            ha="center", va="bottom", fontsize=8.3, color=C_AMBER, fontweight="bold")
    ax.text(26.2, y_1b_e, "JAM (+25)", ha="left", va="center", fontsize=8.3, color=C_AMBER, fontweight="bold")

    # World 1B Pos control: 0 -> 9 (guess) -> continues (0 jams)
    ax.plot([0, 9], [y_1b_p, y_1b_p], color=C_TEAL, lw=3.2, zorder=3)
    ax.plot([9, 45], [y_1b_p, y_1b_p], color=C_TEAL, lw=2.2, ls="--", zorder=3)
    ax.scatter([0], [y_1b_p], s=80, color=C_TEAL, zorder=5)
    ax.scatter([9], [y_1b_p], s=85, marker="D", color=C_TEAL, zorder=6)
    ax.text(9, y_1b_p - 0.18, "free choice (+9)\n0 jams (45-step horizon)", ha="center", va="top",
            fontsize=7.7, color=C_TEAL, fontweight="bold")

    ax.axhline(1.30, color="#DDDDDD", lw=1.0, ls="-")
    ax.axvline(0, color="#222222", lw=1.2, ls=":")
    ax.text(0, 3.12, "Fork: global 5D projection\nwindow becomes empty", ha="center", va="bottom",
            fontsize=8.1, fontweight="bold", color="#222222")

    # Census callout box
    ax.text(37.5, 0.38,
            "79-World Out-of-Sample Census\n(k ∈ 0..79 \\ {7}):\n• 3 early empty forks (1B, 5B, 21B)\n• 3/3 pure forced to jam (+25)\n• 0/3 window-empty escapes\n• 0/3 window-positive jams",
            ha="center", va="center", fontsize=7.8, color="#222222",
            bbox=dict(boxstyle="round,pad=0.4", facecolor=C_LIGHT, edgecolor="#BBBBBB", lw=0.9))

    ax.set_yticks([y_1b_p, y_1b_e, y_w7_p, y_w7_e])
    ax.set_yticklabels([
        "World 1B (271 tris)\nWindow-Positive Sibling",
        "World 1B (271 tris)\nWindow-Empty Arm",
        "World 7 (782 tris)\nWindow-Positive Sibling",
        "World 7 (782 tris)\nWindow-Empty Arm",
    ], fontsize=8.5, fontweight="bold")
    ax.set_xlabel("Batches After Fork Step (Relative Time)")
    ax.set_xlim(-2.0, 50.0)
    ax.set_ylim(-0.62, 3.55)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", ls=":", alpha=0.45)
    ax.set_title("Figure 1: The Delayed News — Global 5D Window Loss Arrives Locally Only After a Finite Causal Delay", pad=10)

    plt.tight_layout()
    out = FIG_DIR / "fig1_delayed_news.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig2():
    """Figure 2 — Single-World Domino Relay on Real World 1B Penrose Geometry + Handoff Accuracy."""
    d = load_json(RES / "heldout_25_52.json")["world_1B_agreement_and_geom"]
    tris = d["patch_tris_xy"]
    longest_ch = d["longest_chain_coords"]
    jam_ch = d["jam_chain_coords"]
    blocked = d["blocked_edges_xy"]

    fig = plt.figure(figsize=(10.4, 4.9), dpi=300)
    gs = GridSpec(1, 2, width_ratios=[1.35, 0.85], wspace=0.22,
                  left=0.04, right=0.97, top=0.87, bottom=0.17)

    # Left panel: Real World 1B Penrose patch with forced constraint chains & collision edges
    ax = fig.add_subplot(gs[0, 0])
    all_x, all_y = [], []
    for ttype, p0, p1, p2 in tris:
        pts = np.array([p0, p1, p2])
        all_x.extend(pts[:, 0])
        all_y.extend(pts[:, 1])
        fc = "#EDF2F7" if ttype == 0 else "#E2E8F0"
        poly = mpatches.Polygon(pts, closed=True, facecolor=fc, edgecolor="#CBD5E0", linewidth=0.35, zorder=1)
        ax.add_patch(poly)

    # Plot longest 25-step chain (teal)
    lmids = [((c["p0"][0] + c["p1"][0]) / 2, (c["p0"][1] + c["p1"][1]) / 2) for c in longest_ch]
    if lmids:
        lx, ly = zip(*lmids)
        ax.plot(lx, ly, color=C_TEAL, lw=2.3, alpha=0.90, zorder=4, label="Longest chain (25 transfers)")
        ax.scatter(lx, ly, s=16, color=C_TEAL, zorder=5)

    # Plot 9-step jam-feeding chain (warm amber)
    jmids = [((c["p0"][0] + c["p1"][0]) / 2, (c["p0"][1] + c["p1"][1]) / 2) for c in jam_ch]
    if jmids:
        jx, jy = zip(*jmids)
        ax.plot(jx, jy, color=C_AMBER, lw=2.8, alpha=0.95, zorder=6, label="Jam-feeding chain (9 steps, 16..24)")
        ax.scatter(jx, jy, s=22, color=C_AMBER, zorder=7)
        # Highlight withheld step-20 tile (index 4)
        if len(jmids) > 4:
            ax.scatter([jx[4]], [jy[4]], s=85, facecolors="none", edgecolors="#111111", lw=1.8, zorder=8,
                       label="Withheld mid-chain tile (step 20)")

    # Plot blocked edges (bold crimson)
    for idx_b, (b0, b1) in enumerate(blocked):
        ax.plot([b0[0], b1[0]], [b0[1], b1[1]], color=C_CRIMSON, lw=3.8, solid_capstyle="round", zorder=9,
                label="Blocked collision edges (step 25)" if idx_b == 0 else None)

    pad_x = (max(all_x) - min(all_x)) * 0.06
    pad_y = (max(all_y) - min(all_y)) * 0.08
    ax.set_xlim(min(all_x) - pad_x, max(all_x) + pad_x)
    ax.set_ylim(min(all_y) - pad_y, max(all_y) + pad_y)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.legend(loc="upper center", bbox_to_anchor=(0.50, -0.02), ncol=2,
              fontsize=7.4, frameon=True, facecolor="white", edgecolor="#CCCCCC")
    ax.set_title("(a) World 1B Patch at Jam (900+ Triangles) & Confirmed Forced Chains", pad=6)

    # Right panel: Single-world handoff accuracy comparison (World 7 vs World 1B)
    ax2 = fig.add_subplot(gs[0, 1])
    worlds = ["World 7\n(Discovery)\n589 / 590", "World 1B\n(Out-of-Sample)\n147 / 149"]
    accs = [100.0 * 589 / 590, 100.0 * 147 / 149]
    bars = ax2.bar(worlds, accs, width=0.52, color=[C_BLUE, C_AMBER], edgecolor="white")
    for rect, v in zip(bars, accs):
        ax2.text(rect.get_x() + rect.get_width() / 2, v + 0.15, f"{v:.2f}%",
                 ha="center", va="bottom", fontsize=9.2, fontweight="bold", color="#222222")
    ax2.set_ylim(94.0, 101.2)
    ax2.set_ylabel("Next-Batch Handoff Confirmation (%)")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="y", ls=":", alpha=0.5)
    ax2.set_title("(b) Single-World Handoff Accuracy", pad=6)

    fig.suptitle("Figure 2: Edge-to-Edge Constraint Propagation Inside a Single Growing World",
                 fontsize=11.8, fontweight="bold", y=0.97)
    out = FIG_DIR / "fig2_domino_relay.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig3():
    """Figure 3 — The Half-Speed Staircase (World 7 vs. Out-of-Sample World 1B)."""
    h = np.arange(8)
    w7_dt = np.array([0, 0, 1, 1, 2, 2, 3, 3])   # 99, 99, 100, 100, 101, 101, 102, 102
    w1b_dt = np.array([0, 1, 1, 2, 2, 3, 3, 3])  # 25, 26, 26, 27, 27, 28, 28, 28

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.3, 4.4), dpi=300, sharey=True)

    for ax, dt, base_t, title, col, formula in [
        (ax1, w7_dt, 99, "(a) World 7 (Discovery, North & South Chains)", C_BLUE, "ΔT = ⌊h / 2⌋   (99 → 102)"),
        (ax2, w1b_dt, 25, "(b) World 1B (Out-of-Sample, Step-20 Tile)", C_AMBER, "ΔT = ⌈h / 2⌉  (h=0..6), saturates at h=7"),
    ]:
        # Reference lines: slope 1 (single front) and slope 1/2 (head-on collision)
        ax.plot(h, h, color="#BBBBBB", lw=1.2, ls=":", label="Unit speed (slope 1, single front)")
        ax.plot(h, 0.5 * h, color=C_TEAL, lw=1.4, ls="--", label="Half speed (slope 1/2, head-on collision)")
        ax.step(h, dt, where="post", color=col, lw=2.6, zorder=4, label=formula)
        ax.scatter(h, dt, s=55, color=col, zorder=5)
        for hi, dti in zip(h, dt):
            ax.text(hi, dti + 0.18, f"{base_t + dti}", ha="center", va="bottom",
                    fontsize=7.8, fontweight="bold", color=col)
        ax.set_xticks(h)
        ax.set_xlabel("Single-Tile Withholding Delay  h  (batches)")
        ax.set_xlim(-0.4, 7.5)
        ax.set_ylim(-0.3, 4.5)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(ls=":", alpha=0.45)
        ax.legend(loc="upper left", fontsize=7.6, frameon=True, facecolor="white", edgecolor="#DDDDDD")
        ax.set_title(title, pad=8)

    ax1.set_ylabel("Jam Arrival Shift  ΔT(h) = T_jam(h) − T_jam(0)  (batches)")
    ax2.annotate("saturation\n(opposing front\narrives)", xy=(7, 3.0), xytext=(5.5, 1.35),
                 ha="center", fontsize=7.6, color=C_CRIMSON, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=C_CRIMSON, lw=1.2))

    fig.suptitle("Figure 3: The Half-Speed Staircase — Proof of Head-On Collision Between Two Advancing Fronts",
                 fontsize=11.6, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    out = FIG_DIR / "fig3_half_speed_staircase.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig4():
    """Figure 4 — When Space Becomes a Clock (64-Pair Interferometer + Redundant Agreement)."""
    fig = plt.figure(figsize=(10.5, 4.7), dpi=300)
    gs = GridSpec(1, 2, width_ratios=[1.2, 0.95], wspace=0.28,
                  left=0.07, right=0.97, top=0.85, bottom=0.14)

    # Left panel: 8x8 matrix of collision step T = 106 - ceil((a+b)/2) and position 4.5 + (a-b)/2
    ax1 = fig.add_subplot(gs[0, 0])
    mat_T = np.zeros((8, 8))
    for a in range(8):
        for b in range(8):
            mat_T[a, b] = 106 - math.ceil((a + b) / 2)

    im = ax1.imshow(mat_T, origin="lower", cmap="YlGnBu", aspect="equal")
    for a in range(8):
        for b in range(8):
            pos = 4.5 + (a - b) / 2.0
            tval = int(mat_T[a, b])
            p_str = f"{pos:.1f}" if (a - b) % 2 == 0 else f"{int(pos)}"
            tc = "white" if tval >= 103 else "#1A202C"
            ax1.text(b, a, f"{tval}\n@{p_str}", ha="center", va="center", fontsize=6.4, color=tc, fontweight="bold")

    ax1.set_xticks(range(8))
    ax1.set_yticks(range(8))
    ax1.set_xlabel("Right-Front Advance  b  (batches)")
    ax1.set_ylabel("Left-Front Advance  a  (batches)")
    ax1.set_title("(a) 8-Edge Collision Clock: All 64 Pairs (a, b) Invertible\n(Cell = Jam Step T @ Collision Position j)", pad=8)
    cb = fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)
    cb.set_label("First Blocked Step T", fontsize=8.3)

    # Right panel: Redundant Agreement (World 7: 310/310 vs World 1B: 14/14)
    ax2 = fig.add_subplot(gs[0, 1])
    cats = ["World 7\n(49 distinct edges)", "World 1B\n(14 distinct edges)"]
    agree_pct = [100.0, 100.0]
    conflict_pct = [0.0, 0.0]
    x = np.arange(len(cats))
    b1 = ax2.bar(x, agree_pct, width=0.50, color=C_TEAL, edgecolor="white", label="Two-sided neighbours agree & placed next batch")
    ax2.bar(x, conflict_pct, width=0.50, bottom=agree_pct, color=C_CRIMSON, label="Two-sided conflicts (0 / 324 total)")

    ax2.text(0, 52, "310 / 310\n(100.0%)\n0 conflicts\n\n20 type-0,\n29 type-1 edges",
             ha="center", va="center", fontsize=8.3, color="white", fontweight="bold")
    ax2.text(1, 52, "14 / 14\n(100.0%)\n0 conflicts\n\n4 type-0,\n10 type-1 edges",
             ha="center", va="center", fontsize=8.3, color="white", fontweight="bold")

    ax2.set_xticks(x)
    ax2.set_xticklabels(cats, fontsize=8.6, fontweight="bold")
    ax2.set_ylabel("Two-Sided Agreement & Survival (%)")
    ax2.set_ylim(0, 118)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper center", fontsize=7.6, frameon=True, facecolor="white", edgecolor="#DDDDDD")
    ax2.set_title("(b) When Two Fronts Agree: Redundant Backup", pad=8)

    fig.suptitle("Figure 4: Space as a Timing Interferometer (64/64 Round-Trip) & Redundant Neighbour Cushioning",
                 fontsize=11.5, fontweight="bold", y=0.97)
    out = FIG_DIR / "fig4_space_as_a_clock.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print("ALL 4 PAPER 6 FIGURES GENERATED SUCCESSFULLY!")
