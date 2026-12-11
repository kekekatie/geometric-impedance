# Staggered Onset Forensic Addendum: Hidden Seesaw on `Δ_order = 0` & the `Pen_coll` `(1,1)` vs. `(2,2)` Clue

*Branch: `experiment/staggered-onset-d4-2026-12-11` (addendum to `f6097b0`). Exact matched per-config lineup across all `74,306` (`Pen_coll`) and `106,031` (`AB_coll2`) ordinary-fault configs (`12` full-table spot checks, **0 mismatches**, `max_posterior_difference = 0.0`).*

---

## 1. Hidden-Seesaw Check on `Δ_order = 0`: Individual Histories *Do* Care Which Scar Came First!

Tallying gross positive and gross negative per-config differences separately for `dg_true(1,2) − dg_true(2,1)` (`order_dG`) and raw `g_AB(1,2) − g_AB(2,1)` (`order_gAB`):

| Pair | Contrast | Nonzero Configs | Gross Positive (`+pp`) | Gross Negative (`−pp`) | **Net (`pp`)** |
|---|---|---:|---:|---:|---:|
| **`Pen_coll`** `(q4, q5)` | **`order_dG`** `(1,2)−(2,1)` | **`96`** | `49` (`+0.002300`) | `47` (`−0.002300`) | **`+0.000000`** |
| **`Pen_coll`** `(q4, q5)` | `order_gAB` `(1,2)−(2,1)` | `118` | `61` (`+0.003604`) | `57` (`−0.003398`) | `+0.000206` |
| **`AB_coll2`** `(q10, q12)` | **`order_dG`** `(1,2)−(2,1)` | **`66`** | `33` (`+0.001791`) | `33` (`−0.001791`) | **`+0.000000`** |
| **`AB_coll2`** `(q10, q12)` | `order_gAB` `(1,2)−(2,1)` | `152` | `77` (`+0.004606`) | `75` (`−0.004478`) | `+0.000128` |

**Finding:** `Δ_order = 0.000000 pp` is **not** zero configuration-by-configuration—it is a **Hidden Seesaw** in both tilings (`49 vs. 47` on `Pen_coll`, `33 vs. 33` on `AB_coll2`)! Individual histories genuinely care which scar broke first (e.g., on `Pen_coll`, `X3@t1 + X18@t1` gives **`+0.5`** while its round-swapped twin `X3@t2 + X18@t2` gives **`−0.5`**), and those `t=1 ↔ t=2` mirror histories cancel identically in the aggregate sum.

---

## 2. The `Pen_coll` `(1,1)` vs. `(2,2)` (`+0.000206 pp`) Clue — Solved!

| Pair | `sim_11_vs_22_gAB` `gAB(2,2)−gAB(1,1)` | `single_A_1_vs_2` `gA(1)−gA(2)` | `single_B_1_vs_2` `gB(1)−gB(2)` | **`sim_11_vs_22_dG`** `dG(2,2)−dG(1,1)` | **`order_gAB`** `gAB(1,2)−gAB(2,1)` | **`order_dG`** `dG(1,2)−dG(2,1)` |
|---|---:|---:|---:|---:|---:|---:|
| **`Pen_coll`** `(q4, q5)` | **`+0.000000`** | **`+0.000206`** | `+0.000000` | **`+0.000206`** | **`+0.000206`** | **`+0.000000`** |
| **`AB_coll2`** `(q10, q12)` | **`−0.000128`** | **`+0.000128`** | `+0.000000` | **`+0.000000`** | **`+0.000128`** | **`+0.000000`** |

**Exact Mechanism (Live-Boundary `t=2 → t=3` Asymmetry):**
1. **Why single-scar `t=1` vs. `t=2` is slightly asymmetric (`+0.000206 pp` on `q4`, `+0.000128 pp` on `q10`):** Measurement faults `MZ@t1` flip archived rounds `(1, 2)` (cancelling inside `bz = d0 ^ d1 ^ d2`), whereas `MZ@t2` straddles the **archive-to-live boundary** `(2, 3)` (appearing in both `bz` and live `d(3)`). That `t=2 / t=3` live boundary creates a tiny single-scar `t=1 > t=2` asymmetry (`+0.000206 pp` on `q4`, `+0.000128 pp` on `q10`).
2. **Why `(1,2)` vs. `(2,1)` still landed at `0.000000 pp` on BOTH pairs:** In `order_gAB`, `q4`'s `+0.000206 pp` (and `q10`'s `+0.000128 pp`) shows up identically in `g_AB(1,2) − g_AB(2,1)` **and** in `g_A(1) − g_A(2)`, so subtracting the matched single-scar baselines cancels it identically to **`0.000000 pp`** in `order_dG`!
3. **Why `(1,1)` vs. `(2,2)` shifted by `+0.000206 pp` on `Pen_coll` but stayed `0.000000 pp` on `AB_coll2`:** On `AB_coll2`, `g_AB(2,2) − g_AB(1,1) = −0.000128 pp` tracked `g_A(2) − g_A(1) = −0.000128 pp` identically (cancelling to `0.000000 pp`), whereas on `Pen_coll`, `g_AB(2,2) − g_AB(1,1)` was `0.000000 pp`, leaving `−(g_A(2) − g_A(1)) = +0.000206 pp` exposed in `sim_11_vs_22_dG`!
