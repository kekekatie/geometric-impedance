# Pre-Registered Protocol: Moving-Seam Control (`1 | 2` vs. `2 | 3` vs. `3 | 4`)

**Branch:** `experiment/staggered-onset-d4-2026-12-11`  
**Status:** FROZEN before scoring  
**Design:** Astra's moving-seam control check (follow-up to `98927db`)

---

## 1. Question & Setup

Hold the two lost edges fixed on the exact same onset rounds and move only the decoder's archive/live compression seam across the **exact same 5-round physical window `t ∈ {0, 1, 2, 3, 4}`** (`T = 5`, `w_dec = 3`, `p = 0.001`, exhaustive $k \le 2$ ordinary-fault ensemble, `nd_infer.py` and `nd_surface.py` untouched).

- **Clarification of window notation:** In the untouched `nd_surface.py` engine (`T = 5`, rounds `{0, 1, 2, 3, 4}`), the standard `(3, 3)` label refers to `(w_dec = 3, w_frame = 3)`, whose archive/live split is `N_arch = 3` archived rounds `{0, 1, 2}` and `N_live = 2` live rounds `{3, 4}` (seam `2 | 3`). Moving the seam while holding the 5-round physical histories and `thick` decoder 100% fixed yields three exact splits:
  1. **Earlier Seam `1 | 2` (`N_arch = 2, N_live = 3`):** Archived `{0, 1}` (boundary parity `D[k,0] ^ D[k,1]`), Live `{2, 3, 4}`. Evaluated at fixed scars **`(1, 2)` vs. `(2, 1)`** (now straddling the seam), plus matched `t ∈ {1, 2}` single-scar baselines and `G0(1|2)`.
  2. **Baseline Seam `2 | 3` (`N_arch = 3, N_live = 2`):** Archived `{0, 1, 2}`, Live `{3, 4}`. Already scored in `f6097b0` (`(1, 2)` vs. `(2, 1)`, inside archive) and `98927db` (`(2, 3)` vs. `(3, 2)`, straddling seam).
  3. **Later Seam `3 | 4` (`N_arch = 4, N_live = 1`):** Archived `{0, 1, 2, 3}` (boundary parity `D[k,0] ^ D[k,1] ^ D[k,2] ^ D[k,3]`), Live `{4}`. Evaluated at fixed scars **`(2, 3)` vs. `(3, 2)`** and **`(2, 2)`** (all now swallowed inside the archive), plus matched `t ∈ {2, 3}` single-scar baselines and `G0(3|4)`.

- **Pairs:** Same 4 pairs:
  - `Pen_coll (q4, q5)` and `Pen_touch (q3, q9)` on `Pen_d4_mid` (`n = 26`, `74,306` configs)
  - `AB_coll2 (q10, q12)` and `AB_touch (q5, q12)` on `AB_2scar` (`n = 31`, `105,112` configs)
- **Decoder & Scoring:** Exact Known-$(t_A, t_B)$, unframed (`frame = None`), background-corrected (`G0` recomputed at each seam) `X_A + X_B` bounded decoder (`w_dec = 3`), exhaustive $k \le 2$, full-table spot checks (`fullscan = True`) requiring `0` mismatches (`max_posterior_difference = 0.0`).

---

## 2. Pre-Registered Predictions (M1, M2, M3)

### M1 — Seam-Following Arrow of Time
- **At fixed `(1, 2)` vs. `(2, 1)`:** Moving the seam earlier from `2 | 3` to `1 | 2` cuts between the two scars. Aggregate order asymmetry $\Delta_{\text{arrow}} = \Delta G^{\text{true}}(1, 2) - \Delta G^{\text{true}}(2, 1)$ should switch **from `0.000000 pp` (4-for-4) to nonzero across all 4 pairs**, with the **same directional signs** as the `2 | 3` seam (`Pen_coll > 0`, `Pen_touch < 0`, `AB_coll2 > 0`, `AB_touch > 0`).
- **At fixed `(2, 3)` vs. `(3, 2)`:** Moving the seam later from `2 | 3` to `3 | 4` swallows both scars back inside the archive `{0, 1, 2, 3}`. Aggregate order asymmetry $\Delta_{\text{arrow}} = \Delta G^{\text{true}}(2, 3) - \Delta G^{\text{true}}(3, 2)$ should **collapse back to exact `0.000000 pp` across all 4 pairs**.

### M2 — Seam-Following $k=1$ Collision Cliff & $N_{\text{arch}} / (N_{\text{arch}} - 1)$ Law
- Report $k=1$ and total $\Delta G^{\text{true}}$ separately.
- **At fixed `(1, 2)` / `(2, 1)` under Seam `1 | 2`:** The $k=1$ collision excess (`+0.205762 pp` on `Pen_coll`, `+0.191733 pp` on `AB_coll2` under Seam `2 | 3`) should **collapse to exact `0.000000 pp`**.
- **At fixed `(2, 3)` / `(3, 2)` under Seam `3 | 4`:** The $k=1$ collision excess (`0.000000 pp` under Seam `2 | 3`) should **snap back ON** to a large positive value.
- **Exact $N_{\text{arch}} / (N_{\text{arch}} - 1)$ bonus check:** Comparing staggered `(2, 3)` / `(3, 2)` against simultaneous `(2, 2)` inside the 4-round archive `{0, 1, 2, 3}`, the $k=1$ staggered-vs.-simultaneous amplification ratio should shift from exact **`3/2 = 1.500000×`** (at `N_arch = 3`) to exact **`4/3 = 1.333333×`** (at `N_arch = 4`), because simultaneous `(2, 2)` leaves 1 of 4 archived rounds ambiguous (`3/4` rescued by `thick`) whereas staggered `(2, 3)` rescues all `4/4` archived rounds.

### M3 — Does `AB_touch` Follow the Seam Too?
- **Under Seam `1 | 2`:** `AB_touch` at `(1, 2)` vs. `(2, 1)` straddles the seam and should show positive seam lift and positive order asymmetry (`(1, 2) > (2, 1)`).
- **Under Seam `3 | 4`:** `AB_touch` at `(2, 3)` vs. `(3, 2)` is swallowed inside the archive; its order asymmetry should collapse to `0.000000 pp`, and its staggered-vs.-simultaneous `(2, 3)` vs. `(2, 2)` ratio can be compared directly against the `2.000×` archive doubling seen under Seam `2 | 3`.
