# Pre-Registered Protocol: Breaking the Arrow of Time — Past (`t=1`) vs. Live (`t=3`) Scars on `d=(4,4)`

*Branch: `experiment/staggered-onset-d4-2026-12-11`. Frozen before scoring. Reuses `Indexed2Staggered` (`nd_infer.py` untouched, unframed, background-corrected `X_A + X_B`, `p = 0.001`, exhaustive $k \le 2$, `0` full-table mismatches) with onsets `(tA, tB) ∈ {(1,1), (3,3), (1,3), (3,1)}`.*

---

## 1. Scientific Question
When both scars broke inside the archive (`(1, 2)` vs. `(2, 1)`), aggregate causal ordering asymmetry vanished identically (`Δ_order = 0.000000 pp`, 4-for-4) because archived rounds `1` and `2` enter `bz = d0 ^ d1 ^ d2` symmetrically.

Here we break that temporal symmetry directly by placing **one scar in the past archive (`t = 1`) and the second scar in the live window (`t = 3`)**, comparing:
- **`(1, 3)`:** Past A, Live B
- **`(3, 1)`:** Live A, Past B
- **`(1, 1)`:** Both Past (archive baseline)
- **`(3, 3)`:** Both Live (live baseline)

Each cell is matched to its exact onset-specific single-scar baselines $G_A(t_A)$ and $G_B(t_B)$ with $G(\varnothing)$ subtracted, yielding the **Arrow-of-Time Asymmetry**:
$$\Delta_{\text{arrow}} = \Delta G^{\text{true}}(1, 3) - \Delta G^{\text{true}}(3, 1).$$

---

## 2. Target Pairs & Pre-Registered Predictions
Tested on the exact same 4 pairs as `93a39aa`: `Pen_coll (q4, q5)` (symmetric collision), `Pen_touch (q3, q9)` (asymmetric MidYard+CornerEar screening), `AB_coll2 (q10, q12)` (asymmetric MidYard+CornerEar collision), and `AB_touch (q5, q12)` (asymmetric MidYard+CornerEar weight-5 bridge).

- **A1 (Genuine Arrow of Time on Asymmetric Pairs):** Breaking the archive/live symmetry (`t=1` vs. `t=3`) on asymmetric MidYard+CornerEar pairs (`AB_coll2`, `AB_touch`, `Pen_touch`) tests whether genuine aggregate causal order asymmetry ($\Delta_{\text{arrow}} \ne 0$) emerges once one scar is past and one is live.
- **A2 (Live-Window Collision Shift):** Because a live erasure at `t = 3` does not enter `bz = d0 ^ d1 ^ d2`, moving one or both colliding scars to `t = 3` tests whether the `k=1` collision excess collapses (`(3,3)`) or transforms (`(1,3)` / `(3,1)`) relative to `(1,1)` (`+0.18 pp`) and `(1,2)` (`+0.27 pp`).
- **A3 (Symmetric Control):** On structurally symmetric `Pen_coll (q4, q5)`, $\Delta_{\text{arrow}}$ should stay small or zero.
