# Breaking the Arrow of Time: Past (`t=1`) vs. Live (`t=3`) Scars on `d=(4,4)` — Handback

*Branch: `experiment/staggered-onset-d4-2026-12-11`. Pre-registered protocol (`A1`, `A2`, `A3`) frozen before scoring in commit [`138139e`](https://github.com/kekekatie/geometric-impedance/commit/138139e). Exact Known-$(t_A, t_B)$, unframed, background-corrected `X_A + X_B` `(3,3)` bounded decoder (`Indexed2Staggered`, `nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, **48 full-table spot checks**, **0 mismatches**, `max_posterior_difference = 0.0`).*

---

## Complete Past (`t=1`) vs. Live (`t=3`) Matrix

| Pair (`n`) | Both Past `(1,1)` $\Delta G^{\text{true}}$ (`pp`) | **Past A, Live B `(1,3)`** $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Live A, Past B `(3,1)`** $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | Both Live `(3,3)` $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Arrow Asymmetry $\Delta_{\text{arrow}} = (1,3)−(3,1)$** | Archive `Δ_order` `(1,2)−(2,1)` *(from `f6097b0`)* |
|---|---:|---:|---:|---:|---:|---:|
| **`Pen_coll`** `(q4,q5)` (`26`) | `+0.181458` (`86.3×`) | **`−0.000343`** (`0.800×`) | **`−0.000481`** (`0.682×`) | `−0.000618` (`0.438×`) | **`+0.000137 pp`** | `+0.000000 pp` |
| **`Pen_touch`** `(q3,q9)` (`26`) | `−0.001098` (`0.886×`) | **`−0.000137`** (`0.974×`) | **`−0.000069`** (`0.987×`) | `+0.000000` (`1.000×`) | **`−0.000069 pp`** | `+0.000000 pp` |
| **`AB_coll2`** `(q10,q12)` (`31`) | `+0.176507` (`13.2×`) | **`+0.000768`** (`1.076×`) | **`+0.000576`** (`1.108×`) | `+0.000192` (`1.214×`) | **`+0.000192 pp`** | `+0.000000 pp` |
| **`AB_touch`** `(q5,q12)` (`31`) | `+0.000256` (`1.027×`) | **`+0.000640`** (`1.122×`) | **`+0.000512`** (`1.101×`) | `+0.000064` (`1.100×`) | **`+0.000128 pp`** | `+0.000000 pp` |

---

## Three Headline Discoveries (Verdicts on A1, A2, A3)

1. **A1 — Genuine Arrow of Time Broken 4-for-4 Across the Archive/Live Horizon:**
   - Inside the archive (`(1,2)` vs. `(2,1)`), aggregate causal order asymmetry vanished identically (`+0.000000 pp`, 4-for-4).
   - Crossing the archive/live boundary (`(1,3)` vs. `(3,1)`), **every single pair shows a genuine nonzero aggregate Arrow of Time (`Δ_arrow ≠ 0`)**: `+0.000137 pp` (`Pen_coll`), `−0.000069 pp` (`Pen_touch`), `+0.000192 pp` (`AB_coll2`), and `+0.000128 pp` (`AB_touch`)!
   - On both asymmetric AB `MidYard + CornerEar` pairs (`AB_coll2` and `AB_touch`), putting the **MidYard in the past and the Corner Ear live `(1, 3)`** yields strictly larger excess than putting the Corner Ear in the past and the MidYard live `(3, 1)`.
2. **A2 — The Archive Horizon Collision Cliff (`+0.27 pp` → `0.000 pp` in $k=1$):**
   - On both `Pen_coll` and `AB_coll2`, the giant $k=1$ collision explosion (`+0.137` / `+0.128 pp` simultaneous, `+0.206` / `+0.192 pp` staggered inside the archive) **collapses identically to `0.000000 pp`** the moment *even one* scar enters the live window (`t = 3`)!
   - Because `thin` observes live round `t = 3` in full, a live scar can no longer combine with an archived scar inside `bz = d0 ^ d1 ^ d2` to create a $k=1$ blind spot. In fact, `Pen_coll` **flips sign** from `+86.3×` collision to **`0.800× / 0.682× / 0.438×` sub-additive screening**!
3. **Horizon-Straddling Peak on `AB_touch`:**
   - On the weight-5 bridge pair `AB_touch (q5, q12)`, straddling the archive/live horizon (`(1, 3) = +0.000640 pp`, `1.122×`) produces **2.5×** more excess than Both Past `(1, 1)` (`+0.000256 pp`) and **10×** more than Both Live `(3, 3)` (`+0.000064 pp`).
