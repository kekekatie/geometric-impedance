"""Generate the 4 publication-grade 300-DPI figures for Paper 5.

Reads directly from committed JSON results and patch geometries.
Outputs to exploratory/staggered_onset_d4_2026-12-11/paper/figures/:
  - fig1_pencil_line.png
  - fig2_counting_mechanism.png
  - fig3_quiet_zero.png
  - fig4_moving_seam_control.png
"""

import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.gridspec import GridSpec

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
PATCH_DIR = ROOT.parent / "two_scar_lightcone_d4_2026-11-28" / "results"
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

# Clean publication palette (colorblind-friendly)
C_ARCH = "#2B5B84"       # deep slate blue (compressed archive)
C_ARCH_LT = "#D6E4F0"    # light slate blue fill
C_LIVE = "#D97724"       # warm amber (live window)
C_LIVE_LT = "#FCE8D5"    # light amber fill
C_BLIND = "#C0392B"      # crimson (blind round / negative)
C_BLIND_LT = "#FADBD8"
C_POS = "#1F7A6E"        # teal (positive / rescued)
C_POS_LT = "#D1F0EB"
C_PEN = "#3B5998"        # Penrose indigo
C_AB = "#C95B2B"         # AB terracotta
C_GRAY = "#5A626A"
C_LIGHT = "#F5F6F8"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "axes.edgecolor": "#444444",
    "axes.linewidth": 0.8,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def draw_patch_mini(ax, patch_json, qA, qB, title, subtitle):
    """Draw actual aperiodic tiling patch with lost edges (qA, qB) highlighted."""
    verts = {v["id"]: v["xy"] for v in patch_json["vertices"]}
    # Draw faces lightly
    for f in patch_json["faces"]:
        pts = np.array([verts[vid] for vid in f["vertices"]])
        poly = mpatches.Polygon(pts, closed=True, facecolor="#F2F4F7", edgecolor="#C5CCD6", linewidth=0.7, zorder=1)
        ax.add_patch(poly)
    # Draw edges
    for e in patch_json["edges"]:
        p0, p1 = verts[e["vertices"][0]], verts[e["vertices"][1]]
        q = e["qubit"]
        if q == qA:
            ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=C_BLIND, lw=3.2, solid_capstyle="round", zorder=4)
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            ax.scatter([mx], [my], color=C_BLIND, s=26, zorder=5)
        elif q == qB:
            ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=C_POS, lw=3.2, solid_capstyle="round", zorder=4)
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            ax.scatter([mx], [my], color=C_POS, s=26, zorder=5)
        elif q is not None:
            ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color="#7F8C9B", lw=0.9, zorder=2)
        else:
            ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color="#BFC7D1", lw=0.6, linestyle="--", zorder=2)
    xs = [xy[0] for xy in verts.values()]
    ys = [xy[1] for xy in verts.values()]
    pad_x = (max(xs) - min(xs)) * 0.12
    pad_y = (max(ys) - min(ys)) * 0.14
    ax.set_xlim(min(xs) - pad_x, max(xs) + pad_x)
    ax.set_ylim(min(ys) - pad_y, max(ys) + pad_y)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"{title}\n{subtitle}", fontsize=8.8, pad=3)


def make_fig1():
    """Figure 1 — The Pencil Line: 5 fixed rounds, 3 aligned seams, + 4 site-pair maps."""
    pen = load_json(PATCH_DIR / "Pen_d4_mid.json")
    ab = load_json(PATCH_DIR / "AB_2scar.json")

    fig = plt.figure(figsize=(10.5, 6.4), dpi=300)
    gs = GridSpec(2, 4, height_ratios=[1.35, 1.0], hspace=0.35, wspace=0.18,
                  left=0.05, right=0.98, top=0.84, bottom=0.04)

    # Top panel: The Pencil Line
    ax = fig.add_subplot(gs[0, :])
    seams = [
        dict(y=2.2, n_arch=2, label="Seam 1 | 2\n(N_arch = 2, N_live = 3)",
             scars=(1, 2), badge="Fixed (1, 2) STRADDLES seam\nk=1 OFF | AB arrow ON"),
        dict(y=1.1, n_arch=3, label="Seam 2 | 3  [Baseline]\n(N_arch = 3, N_live = 2)",
             scars=(1, 2), badge="Fixed (1, 2) INSIDE archive  (k=1 ON, Δ=0)\nFixed (2, 3) STRADDLES seam  (k=1 OFF, Δ≠0)"),
        dict(y=0.0, n_arch=4, label="Seam 3 | 4\n(N_arch = 4, N_live = 1)",
             scars=(2, 3), badge="Fixed (2, 3) INSIDE archive\nk=1 BACK ON (exact 4/3)"),
    ]

    for s in seams:
        y = s["y"]
        n_a = s["n_arch"]
        # Draw 5 round boxes t = 0..4
        for t in range(5):
            is_arch = t < n_a
            fc = C_ARCH_LT if is_arch else C_LIVE_LT
            ec = C_ARCH if is_arch else C_LIVE
            rect = mpatches.FancyBboxPatch(
                (t - 0.36, y - 0.28), 0.72, 0.56,
                boxstyle="round,pad=0.03,rounding_size=0.08",
                facecolor=fc, edgecolor=ec, linewidth=1.3, zorder=2
            )
            ax.add_patch(rect)
            ax.text(t, y + 0.08, f"t = {t}", ha="center", va="center",
                    fontsize=9, fontweight="bold", color=ec, zorder=3)
            ax.text(t, y - 0.13, "archived" if is_arch else "live", ha="center", va="center",
                    fontsize=7.3, color=ec, zorder=3)

        # Draw vertical pencil-line seam
        seam_x = n_a - 0.5
        ax.plot([seam_x, seam_x], [y - 0.40, y + 0.40], color="#111111", lw=2.6, ls="--", zorder=5)

        # Mark fixed scar onsets
        tA, tB = s["scars"]
        ax.scatter([tA], [y + 0.34], marker="v", s=65, color=C_BLIND, zorder=6)
        ax.scatter([tB], [y + 0.34], marker="v", s=65, color=C_POS, zorder=6)
        ax.text(tA, y + 0.45, "A", ha="center", va="bottom", fontsize=8, fontweight="bold", color=C_BLIND)
        ax.text(tB, y + 0.45, "B", ha="center", va="bottom", fontsize=8, fontweight="bold", color=C_POS)

        # Left label & right regime badge
        ax.text(-0.55, y, s["label"], ha="right", va="center", fontsize=8.8, fontweight="bold", color="#222222")
        ax.text(4.55, y, s["badge"], ha="left", va="center", fontsize=8.0, color="#333333",
                bbox=dict(boxstyle="round,pad=0.3", facecolor=C_LIGHT, edgecolor="#CCCCCC", lw=0.8))

    # Legend pills at top
    p_arch = mpatches.Patch(facecolor=C_ARCH_LT, edgecolor=C_ARCH, lw=1.2, label="Compressed Archive (XOR parity in thin)")
    p_live = mpatches.Patch(facecolor=C_LIVE_LT, edgecolor=C_LIVE, lw=1.2, label="Live Window (individual rounds in thin)")
    l_seam = plt.Line2D([0], [0], color="#111111", lw=2.2, ls="--", label="Archive / Live Seam (moved while T=5 stays fixed)")
    ax.legend(handles=[p_arch, p_live, l_seam], loc="upper center", bbox_to_anchor=(0.50, 1.13),
              ncol=3, frameon=False, fontsize=8.3)

    ax.set_xlim(-2.25, 7.65)
    ax.set_ylim(-0.55, 2.85)
    ax.axis("off")

    # Bottom row: 4 miniature patch maps
    maps = [
        (pen, 4, 5, "Pen_coll (q4, q5)", "Penrose d=(4,4), colliding"),
        (pen, 3, 9, "Pen_touch (q3, q9)", "Penrose d=(4,4), touching"),
        (ab, 10, 12, "AB_coll2 (q10, q12)", "AB d=(4,4), colliding"),
        (ab, 5, 12, "AB_touch (q5, q12)", "AB d=(4,4), touching"),
    ]
    for idx, (pj, qa, qb, t1, t2) in enumerate(maps):
        axm = fig.add_subplot(gs[1, idx])
        draw_patch_mini(axm, pj, qa, qb, t1, t2)

    fig.suptitle("Figure 1: The Moving-Seam Protocol & Four d = (4, 4) Aperiodic Site Pairs",
                 fontsize=12, fontweight="bold", y=0.98)
    out = FIG_DIR / "fig1_pencil_line.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig2():
    """Figure 2 — The Counting Mechanism: visual blind round + exact 3/2 & 4/3 bars."""
    cert = load_json(RES / "paper5_certificates.json")["cert_D_k1_counting"]

    fig = plt.figure(figsize=(10.5, 4.8), dpi=300)
    gs = GridSpec(1, 2, width_ratios=[1.15, 1.0], wspace=0.28,
                  left=0.04, right=0.97, top=0.86, bottom=0.14)

    # Left panel: visual round-by-round counting diagram
    ax = fig.add_subplot(gs[0, 0])
    rows = [
        ("N_arch = 3\nSim (1, 1)",   3, [0, 2],    1, (1, 1), "2 / 3 rounds"),
        ("N_arch = 3\nStag (1, 2)",  3, [0, 1, 2], None, (1, 2), "3 / 3 rounds  (×3/2)"),
        ("N_arch = 4\nSim (2, 2)",   4, [0, 1, 3], 2, (2, 2), "3 / 4 rounds"),
        ("N_arch = 4\nStag (2, 3)",  4, [0, 1, 2, 3], None, (2, 3), "4 / 4 rounds  (×4/3)"),
    ]
    ys = [3.1, 2.2, 1.0, 0.1]
    for y, (lbl, na, rescued, blind, (tA, tB), rtxt) in zip(ys, rows):
        ax.text(-0.55, y, lbl, ha="right", va="center", fontsize=8.6, fontweight="bold", color="#222222")
        for t in range(5):
            if t < na:
                if t == blind:
                    fc, ec, hatch, txt, tc = C_BLIND_LT, C_BLIND, "///", "BLIND", C_BLIND
                else:
                    fc, ec, hatch, txt, tc = C_POS_LT, C_POS, None, "+1 u₁", C_POS
            else:
                fc, ec, hatch, txt, tc = "#F0F1F3", "#BBBBBB", None, "live", "#888888"
            rect = mpatches.FancyBboxPatch(
                (t - 0.36, y - 0.27), 0.72, 0.54,
                boxstyle="round,pad=0.02,rounding_size=0.07",
                facecolor=fc, edgecolor=ec, linewidth=1.3, hatch=hatch, zorder=2
            )
            ax.add_patch(rect)
            ax.text(t, y + 0.09, f"t={t}", ha="center", va="center", fontsize=8.2, fontweight="bold", color=tc, zorder=3)
            ax.text(t, y - 0.12, txt, ha="center", va="center", fontsize=7.6, fontweight="bold", color=tc, zorder=3)
        # Seam line
        ax.plot([na - 0.5, na - 0.5], [y - 0.35, y + 0.35], color="#222222", lw=2.0, ls="--", zorder=4)
        # Scar dots
        if tA == tB:
            ax.scatter([tA], [y + 0.33], s=50, color="#111111", zorder=5)
            ax.text(tA, y + 0.42, "A=B", ha="center", va="bottom", fontsize=7.2, fontweight="bold")
        else:
            ax.scatter([tA, tB], [y + 0.33, y + 0.33], s=42, color=[C_BLIND, C_ARCH], zorder=5)
            ax.text(tA, y + 0.42, "A", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color=C_BLIND)
            ax.text(tB, y + 0.42, "B", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color=C_ARCH)
        ax.text(4.55, y, rtxt, ha="left", va="center", fontsize=8.3, fontweight="bold",
                color=C_POS if blind is None else "#333333")

    ax.axhline(1.60, color="#DDDDDD", lw=1.0, ls="-")
    ax.set_xlim(-1.85, 6.45)
    ax.set_ylim(-0.45, 3.85)
    ax.axis("off")
    ax.set_title("(a) Single-Fault Bridge Rescues by Round (X7 / X8)", pad=8)

    # Right panel: Exact rational bars for Pen_coll and AB_coll2
    ax2 = fig.add_subplot(gs[0, 1])
    cats = ["N_arch=3\nSim (1,1)", "N_arch=3\nStag (1,2)", "N_arch=4\nSim (2,2)", "N_arch=4\nStag (2,3)"]
    pen_vals = [
        cert["Pen_coll"]["N_arch=3"]["cells"]["(1,1)"]["total_dG_k1_pp_exact"],
        cert["Pen_coll"]["N_arch=3"]["cells"]["(1,2)"]["total_dG_k1_pp_exact"],
        cert["Pen_coll"]["N_arch=4"]["cells"]["(2,2)"]["total_dG_k1_pp_exact"],
        cert["Pen_coll"]["N_arch=4"]["cells"]["(2,3)"]["total_dG_k1_pp_exact"],
    ]
    ab_vals = [
        cert["AB_coll2"]["N_arch=3"]["cells"]["(1,1)"]["total_dG_k1_pp_exact"],
        cert["AB_coll2"]["N_arch=3"]["cells"]["(1,2)"]["total_dG_k1_pp_exact"],
        cert["AB_coll2"]["N_arch=4"]["cells"]["(2,2)"]["total_dG_k1_pp_exact"],
        cert["AB_coll2"]["N_arch=4"]["cells"]["(2,3)"]["total_dG_k1_pp_exact"],
    ]
    int_lbls = ["2 u₁", "3 u₁", "3 u₁", "4 u₁"]
    x = np.arange(len(cats))
    w = 0.36
    b1 = ax2.bar(x - w / 2, pen_vals, width=w, color=C_PEN, label="Pen_coll (X7, u₁ = 0.0686 pp)", edgecolor="white")
    b2 = ax2.bar(x + w / 2, ab_vals, width=w, color=C_AB, label="AB_coll2 (X8, u₁ = 0.0639 pp)", edgecolor="white")

    for rect, ul in zip(b1, int_lbls):
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width() / 2, h + 0.006, f"{h:.3f}\n({ul})",
                 ha="center", va="bottom", fontsize=7.4, color=C_PEN, fontweight="bold")
    for rect in b2:
        h = rect.get_height()
        ax2.text(rect.get_x() + rect.get_width() / 2, h + 0.006, f"{h:.3f}",
                 ha="center", va="bottom", fontsize=7.4, color=C_AB, fontweight="bold")

    # Ratio callout brackets
    ax2.annotate("exact 3/2", xy=(0.5, 0.245), ha="center", fontsize=8.8, fontweight="bold",
                 color="#222222", bbox=dict(boxstyle="round,pad=0.22", fc=C_POS_LT, ec=C_POS, lw=0.9))
    ax2.annotate("exact 4/3", xy=(2.5, 0.315), ha="center", fontsize=8.8, fontweight="bold",
                 color="#222222", bbox=dict(boxstyle="round,pad=0.22", fc=C_POS_LT, ec=C_POS, lw=0.9))

    ax2.set_xticks(x)
    ax2.set_xticklabels(cats, fontsize=8.4)
    ax2.set_ylabel("k = 1 Collision Excess  ΔG_k=1 (pp)")
    ax2.set_ylim(0, 0.36)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="y", ls=":", alpha=0.5)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=8.0)
    ax2.set_title("(b) Exact Rational Counting Law  N_arch / (N_arch − 1)", pad=8)

    fig.suptitle("Figure 2: The Single-Fault Counting Mechanism Behind Exact 3/2 and 4/3 Amplification",
                 fontsize=11.8, fontweight="bold", y=0.97)
    out = FIG_DIR / "fig2_counting_mechanism.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig3():
    """Figure 3 — The Quiet Zero: separate pos/neg tallies, raw vs corrected, + actual round-swapped twin."""
    pen_f = load_json(RES / "Pen_coll_staggered_forensic.json")["tallies"]
    ab_f = load_json(RES / "AB_coll2_staggered_forensic.json")["tallies"]

    fig = plt.figure(figsize=(10.5, 4.7), dpi=300)
    gs = GridSpec(1, 2, width_ratios=[1.25, 0.95], wspace=0.26,
                  left=0.14, right=0.97, top=0.85, bottom=0.15)

    # Left panel: diverging gross positive vs gross negative bars (corrected vs raw separated!)
    ax = fig.add_subplot(gs[0, 0])
    items = [
        ("Pen_coll\nCorrected ΔG", pen_f["order_dG"]),
        ("AB_coll2\nCorrected ΔG", ab_f["order_dG"]),
        ("Pen_coll\nRaw G_AB",     pen_f["order_gAB"]),
        ("AB_coll2\nRaw G_AB",     ab_f["order_gAB"]),
    ]
    ys = np.array([3.3, 2.3, 1.0, 0.0])
    for y, (lbl, t) in zip(ys, items):
        gp = t["gross_pos_pp"]
        gn = t["gross_neg_pp"]
        net = t["net_pp"]
        ax.barh(y, gp, height=0.55, color=C_POS, alpha=0.88, edgecolor="white")
        ax.barh(y, gn, height=0.55, color=C_BLIND, alpha=0.88, edgecolor="white")
        ax.text(gp + 0.00012, y, f"+{gp:.6f}\n({t['pos']} cfgs)", ha="left", va="center",
                fontsize=7.6, color=C_POS, fontweight="bold")
        ax.text(gn - 0.00012, y, f"{gn:.6f}\n({t['neg']} cfgs)", ha="right", va="center",
                fontsize=7.6, color=C_BLIND, fontweight="bold")
        net_str = f"net = {net:+.6f}"
        ax.text(0.0, y + 0.34, net_str, ha="center", va="bottom", fontsize=7.6, fontweight="bold",
                color="#111111" if abs(net) < 1e-9 else "#8B4513")

    ax.axvline(0.0, color="#222222", lw=1.1)
    ax.axhline(1.65, color="#CCCCCC", lw=1.0, ls="--")
    ax.text(-0.0063, 2.8, "Background-\ncorrected\n(exact zero)", ha="left", va="center", fontsize=7.8,
            color="#333333", style="italic")
    ax.text(-0.0063, 0.5, "Raw G_AB\n(unsubtracted\nsingle-scar shift)", ha="left", va="center", fontsize=7.8,
            color="#8B4513", style="italic")

    ax.set_yticks(ys)
    ax.set_yticklabels([it[0] for it in items], fontsize=8.6, fontweight="bold")
    ax.set_xlim(-0.0066, 0.0066)
    ax.set_xlabel("Weighted Order Contrast  (1, 2) − (2, 1)  (pp)")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", ls=":", alpha=0.45)
    ax.set_title("(a) Gross Positive vs. Gross Negative Contributions", pad=10)

    # Right panel: Actual round-swapped twin anatomy on Pen_coll
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis("off")
    ax2.set_title("(b) Concrete Round-Swapped Twin (Pen_coll)", pad=10)

    # Draw two clean twin cards with connecting swap arrow
    card1 = mpatches.FancyBboxPatch((0.04, 0.56), 0.92, 0.36, boxstyle="round,pad=0.03,rounding_size=0.04",
                                    facecolor=C_POS_LT, edgecolor=C_POS, lw=1.4, transform=ax2.transAxes)
    card2 = mpatches.FancyBboxPatch((0.04, 0.06), 0.92, 0.36, boxstyle="round,pad=0.03,rounding_size=0.04",
                                    facecolor=C_BLIND_LT, edgecolor=C_BLIND, lw=1.4, transform=ax2.transAxes)
    ax2.add_patch(card1)
    ax2.add_patch(card2)

    ax2.text(0.50, 0.86, "Config cid = 6484   (k = 2)", ha="center", va="center",
             fontsize=9.2, fontweight="bold", color=C_POS, transform=ax2.transAxes)
    ax2.text(0.50, 0.76, "Faults:  X3 @ t = 1 (Z3, Z4)  +  X18 @ t = 1 (Z6)", ha="center", va="center",
             fontsize=8.1, color="#222222", transform=ax2.transAxes)
    ax2.text(0.50, 0.67, "g_AB(1,2) = 0.0,   g_AB(2,1) = −0.5", ha="center", va="center",
             fontsize=8.0, color="#333333", transform=ax2.transAxes)
    ax2.text(0.50, 0.59, "⇒  Δ_order = +0.5  (+0.000034 pp)", ha="center", va="center",
             fontsize=8.3, fontweight="bold", color=C_POS, transform=ax2.transAxes)

    ax2.annotate("", xy=(0.50, 0.43), xytext=(0.50, 0.55), xycoords=ax2.transAxes, textcoords=ax2.transAxes,
                 arrowprops=dict(arrowstyle="<->", lw=1.8, color="#333333"))
    ax2.text(0.53, 0.49, "Swap rounds  t = 1 ↔ t = 2", ha="left", va="center",
             fontsize=8.2, fontweight="bold", color="#333333", transform=ax2.transAxes)

    ax2.text(0.50, 0.36, "Config cid = 6852   (k = 2)", ha="center", va="center",
             fontsize=9.2, fontweight="bold", color=C_BLIND, transform=ax2.transAxes)
    ax2.text(0.50, 0.26, "Faults:  X3 @ t = 2 (Z3, Z4)  +  X18 @ t = 2 (Z6)", ha="center", va="center",
             fontsize=8.1, color="#222222", transform=ax2.transAxes)
    ax2.text(0.50, 0.17, "g_AB(1,2) = −0.5,   g_AB(2,1) = 0.0", ha="center", va="center",
             fontsize=8.0, color="#333333", transform=ax2.transAxes)
    ax2.text(0.50, 0.09, "⇒  Δ_order = −0.5  (−0.000034 pp)", ha="center", va="center",
             fontsize=8.3, fontweight="bold", color=C_BLIND, transform=ax2.transAxes)

    fig.suptitle("Figure 3: The Quiet Zero — Within-Archive Order Symmetry Is an Active Hidden Seesaw",
                 fontsize=11.8, fontweight="bold", y=0.97)
    out = FIG_DIR / "fig3_quiet_zero.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


def make_fig4():
    """Figure 4 — Moving-Seam Control: separate panels & scales for k=1 cliff and k=2 Δ_arrow."""
    pen12 = load_json(RES / "Pen_d4_mid_seam_12.json")
    pen34 = load_json(RES / "Pen_d4_mid_seam_34.json")
    ab12 = load_json(RES / "AB_2scar_seam_12.json")
    ab34 = load_json(RES / "AB_2scar_seam_34.json")
    pen_stag = load_json(RES / "Pen_coll_staggered.json")
    ab_stag = load_json(RES / "AB_coll2_staggered.json")
    pen_s23 = load_json(RES / "Pen_coll_seam_t23.json")
    pt_s23 = load_json(RES / "Pen_touch_seam_t23.json")
    ab_s23 = load_json(RES / "AB_coll2_seam_t23.json")
    at_s23 = load_json(RES / "AB_touch_seam_t23.json")

    fig = plt.figure(figsize=(10.5, 6.5), dpi=300)
    gs = GridSpec(2, 1, height_ratios=[1.0, 1.15], hspace=0.40,
                  left=0.10, right=0.97, top=0.90, bottom=0.10)

    # Panel A: k=1 collision excess (large scale, 0 to 0.32 pp)
    ax1 = fig.add_subplot(gs[0, 0])
    cats1 = [
        "Fixed (1,2)\nSeam 2 | 3\n(Archive)",
        "Fixed (1,2)\nSeam 1 | 2\n(Straddling)",
        "Fixed (2,3)\nSeam 2 | 3\n(Straddling)",
        "Fixed (2,3)\nSeam 3 | 4\n(Archive)",
    ]
    pen_k1 = [
        pen_stag["cells"]["(1,2)"]["by_k_pp"][1],
        pen12["pairs"]["Pen_coll"]["cells"]["(1,2)"]["dG_true_by_k_pp"][1],
        0.0,
        pen34["pairs"]["Pen_coll"]["cells"]["(2,3)"]["dG_true_by_k_pp"][1],
    ]
    ab_k1 = [
        ab_stag["cells"]["(1,2)"]["by_k_pp"][1],
        ab12["pairs"]["AB_coll2"]["cells"]["(1,2)"]["dG_true_by_k_pp"][1],
        0.0,
        ab34["pairs"]["AB_coll2"]["cells"]["(2,3)"]["dG_true_by_k_pp"][1],
    ]
    x1 = np.arange(len(cats1))
    w = 0.34
    b1 = ax1.bar(x1 - w / 2, pen_k1, width=w, color=C_PEN, label="Pen_coll (q4, q5)", edgecolor="white")
    b2 = ax1.bar(x1 + w / 2, ab_k1, width=w, color=C_AB, label="AB_coll2 (q10, q12)", edgecolor="white")
    for bars, col in [(b1, C_PEN), (b2, C_AB)]:
        for rect in bars:
            h = rect.get_height()
            txt = "0.000" if abs(h) < 1e-9 else f"+{h:.3f}"
            ax1.text(rect.get_x() + rect.get_width() / 2, h + 0.007, txt,
                     ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=col)
    ax1.axvline(1.5, color="#CCCCCC", lw=1.1, ls="--")
    ax1.set_xticks(x1)
    ax1.set_xticklabels(cats1, fontsize=8.5)
    ax1.set_ylabel("k = 1 Collision Excess (pp)")
    ax1.set_ylim(0, 0.33)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="y", ls=":", alpha=0.45)
    ax1.legend(loc="upper center", ncol=2, frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=8.4)
    ax1.set_title("(a) Single-Fault (k = 1) Collision Cliff Follows the Seam (OFF at 1|2, Back ON at 3|4)", pad=8)

    # Panel B: Two-fault order asymmetry Δ_arrow across all 4 pairs (fine scale!)
    ax2 = fig.add_subplot(gs[1, 0])
    cats2 = [
        "Fixed (1,2)−(2,1)\nSeam 2 | 3\n(Archive)",
        "Fixed (1,2)−(2,1)\nSeam 1 | 2\n(Straddling)",
        "Fixed (2,3)−(3,2)\nSeam 2 | 3\n(Straddling)",
        "Fixed (2,3)−(3,2)\nSeam 3 | 4\n(Archive)",
    ]
    series = [
        ("Pen_coll (q4,q5)", C_PEN, [
            0.0,
            pen12["pairs"]["Pen_coll"]["delta_arrow_pp"],
            pen_s23["delta_arrow_seam_pp"],
            pen34["pairs"]["Pen_coll"]["delta_arrow_pp"],
        ]),
        ("Pen_touch (q3,q9)", "#7B9ACC", [
            0.0,
            pen12["pairs"]["Pen_touch"]["delta_arrow_pp"],
            pt_s23["delta_arrow_seam_pp"],
            pen34["pairs"]["Pen_touch"]["delta_arrow_pp"],
        ]),
        ("AB_coll2 (q10,q12)", C_AB, [
            0.0,
            ab12["pairs"]["AB_coll2"]["delta_arrow_pp"],
            ab_s23["delta_arrow_seam_pp"],
            ab34["pairs"]["AB_coll2"]["delta_arrow_pp"],
        ]),
        ("AB_touch (q5,q12)", C_POS, [
            0.0,
            ab12["pairs"]["AB_touch"]["delta_arrow_pp"],
            at_s23["delta_arrow_seam_pp"],
            ab34["pairs"]["AB_touch"]["delta_arrow_pp"],
        ]),
    ]
    x2 = np.arange(len(cats2))
    bw = 0.19
    offsets = [-1.5 * bw, -0.5 * bw, 0.5 * bw, 1.5 * bw]
    for (name, col, vals), off in zip(series, offsets):
        bars = ax2.bar(x2 + off, vals, width=bw, color=col, label=name, edgecolor="white")
        for rect, v in zip(bars, vals):
            if abs(v) > 1e-9:
                va = "bottom" if v > 0 else "top"
                dy = 0.000010 if v > 0 else -0.000010
                ax2.text(rect.get_x() + rect.get_width() / 2, v + dy, f"{v:+.6f}",
                         ha="center", va=va, fontsize=6.8, fontweight="bold", color=col, rotation=0)

    ax2.axhline(0.0, color="#222222", lw=0.9)
    ax2.axvline(1.5, color="#CCCCCC", lw=1.1, ls="--")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(cats2, fontsize=8.5)
    ax2.set_ylabel("Order Asymmetry  Δ_arrow (pp)")
    ax2.set_ylim(-0.000135, 0.000365)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="y", ls=":", alpha=0.45)
    ax2.legend(loc="upper left", ncol=4, frameon=True, facecolor="white", edgecolor="#DDDDDD", fontsize=7.9)
    ax2.set_title("(b) Two-Fault Order Asymmetry Δ_arrow (Fine Scale: AB_touch Locks at +0.000128 pp; ±1 u₂ Residual at 3|4)", pad=8)

    fig.suptitle("Figure 4: Moving-Seam Control — Fixed Scars, Shifting Compression Boundary",
                 fontsize=12, fontweight="bold", y=0.97)
    out = FIG_DIR / "fig4_moving_seam_control.png"
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print("Saved", out)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print("ALL 4 FIGURES GENERATED SUCCESSFULLY!")
