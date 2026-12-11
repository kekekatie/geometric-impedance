# Pre-Registered Protocol: One-Beat Seam Check (`(2, 3)` vs. `(3, 2)`) & `Pen_coll` Symmetry Forensic

*Branch: `experiment/staggered-onset-d4-2026-12-11`. Frozen before scoring. Reuses `Indexed2Staggered` (`nd_infer.py` untouched, Known-$(t_A, t_B)$, unframed, background-corrected `X_A + X_B`, `p = 0.001`, exhaustive $k \le 2$, `0` full-table mismatches) and saved `t=2` (`f6097b0`) and `t=3` (`6d8ea46`) single-scar baselines.*

---

## 1. Scientific Question
Completing the full 3×3 temporal matrix `{(t_A, t_B) ∈ {1, 2, 3}²}` across `Pen_coll (q4, q5)`, `Pen_touch (q3, q9)`, `AB_coll2 (q10, q12)`, and `AB_touch (q5, q12)` by scoring the one-beat archive/live seam cells **`(2, 3)`** vs. **`(3, 2)`**, plus dissecting why nominally symmetric `Pen_coll (q4, q5)` showed `Δ_arrow = +0.000137 pp` at `(1, 3)` vs. `(3, 1)`.

---

## 2. Pre-Registered Checks (`S1`, `S2`, `S3`)
- **S1 (One-Beat Seam Check):** Compute `(2, 3)`, `(3, 2)`, and $\Delta_{\text{arrow}}^{\text{seam}} = \Delta G^{\text{true}}(2, 3) - \Delta G^{\text{true}}(3, 2)$ alongside `(1, 2)−(2, 1)` and `(1, 3)−(3, 1)`. Test whether a one-beat spacing across the `t=2 / t=3` seam suffices to break net order symmetry and whether placing the archived scar directly on the `t=2` seam shifts $\Delta_{\text{arrow}}$ relative to `(1, 3)`.
- **S2 ($k=1$ Cliff & `AB_touch` Peak):** Report $k=1$ and total excess separately (tracking the `+0.206 pp` / `+0.192 pp` $k=1$ collision portions). Test whether $k=1$ remains strictly `0.000000 pp` at `(2, 3)` / `(3, 2)` and whether `AB_touch` retains its horizon-straddling peak across the seam.
- **S3 (`Pen_coll` `(q4, q5)` Asymmetry Forensic):** Line up matched fault configurations on `Pen_coll (q4, q5)` for `(1, 3) − (3, 1)` and `(2, 3) − (3, 2)` (reporting exact fault-configuration tallies and identifying concrete distinguishing fault families) to show what distinguishes `q4` from `q5` to the decoder across the archive/live seam.
