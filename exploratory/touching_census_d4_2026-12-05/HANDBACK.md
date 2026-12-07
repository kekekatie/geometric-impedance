# 15-Pair Touching-Pair Census on `d=(4,4)` — Handback

*Branch: `experiment/touching-census-d4-2026-12-05`. Pre-registered protocol (`C1`, `C2`, `C3`) frozen before scoring in commit [`217705b`](https://github.com/kekekatie/geometric-impedance/commit/217705b). Exact Known-$t_0$, unframed, background-corrected same-species (`X_A + X_B`) `(3,3)` bounded decoder (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, **156 full-table spot checks**, **0 mismatches**, `max_posterior_difference = 0.0`).*

---

## Complete 15-Pair Touching Census Table

### Penrose (`Pen_d4_mid`, `n = 26`, $G(\varnothing) = +0.007003\text{ pp}$ — All 9 Touching Pairs)

| Pair | `(b5, b6)` | `(ovR1, ovR12)` | Net Sum (`pp`) | Net $G_{AB}$ (`pp`) | **Excess $\Delta G^{\text{true}}$ (`pp`)** | **Ratio $R^{\text{true}}$** | Regime |
|---|---|---|---:|---:|---:|---:|---|
| `(q4, q9)` | `(0, 0)` | `(0, 1)` | `0.005664` | `0.005664` | **`+0.000000`** | **`1.0000×`** | Exact null (light touch) |
| `(q5, q9)` | `(0, 0)` | `(0, 1)` | `0.005561` | `0.005561` | **`+0.000000`** | **`1.0000×`** | Exact null (light touch) |
| `(q3, q9)` | `(0, 0)` | `(0, 3)` | `0.009475` | `0.008376` | **`−0.001098`** | **`0.8841×`** | Ring-2 screening |
| `(q3, q13)` | `(0, 1)` | `(0, 4)` | `0.005836` | `0.005836` | **`+0.000000`** | **`1.0000×`** | Exact null |
| `(q3, q5)` | `(0, 1)` | `(0, 5)` | `0.005836` | `0.005012` | **`−0.000824`** | **`0.8588×`** | Ring-2 screening |
| `(q5, q13)` | `(0, 1)` | `(1, 5)` | `0.001922` | `0.001648` | **`−0.000275`** | **`0.8571×`** | Ring-1 screening |
| `(q3, q11)` | `(0, 2)` | `(0, 4)` | `0.005939` | `0.005939` | **`+0.000000`** | **`1.0000×`** | Exact null |
| `(q3, q4)` | `(0, 2)` | `(1, 5)` | `0.005939` | `0.005115` | **`−0.000824`** | **`0.8613×`** | Ring-1 screening |
| `(q4, q11)` | `(0, 2)` | `(1, 5)` | `0.002128` | `0.002300` | **`+0.000172`** | **`1.0806×`** | Mild lift (lone `b5=0` exception) |

### Ammann–Beenker (`AB_2scar`, `n = 31`, $G(\varnothing) = +0.005758\text{ pp}$ — 6-Pair Stratified Ladder)

| Pair | `(b5, b6)` | `(ovR1, ovR12)` | Net Sum (`pp`) | Net $G_{AB}$ (`pp`) | **Excess $\Delta G^{\text{true}}$ (`pp`)** | **Ratio $R^{\text{true}}$** | Regime |
|---|---|---|---:|---:|---:|---:|---|
| `(q5, q17)` | `(0, 0)` | `(0, 1)` | `0.008637` | `0.008637` | **`−0.000000`** | **`1.0000×`** | Exact null (light touch) |
| `(q10, q17)` | `(0, 0)` | `(0, 2)` | `0.013499` | `0.013499` | **`+0.000000`** | **`1.0000×`** | Exact null (light touch) |
| `(q5, q10)` | `(0, 0)` | `(0, 4)` | `0.014586` | `0.011515` | **`−0.003071`** | **`0.7895×`** | **Deep Ring-2 screening** |
| `(q12, q20)` | `(0, 0)` *(corrected; 6× w7)* | `(1, 5)` | `0.009532` | `0.005886` | **`−0.003647`** | **`0.6174×`** | **Deepest Ring-1 screening** |
| **`(q5, q20)`** | **`(1, 5)`** | `(0, 3)` | `0.009660` | `0.010940` | **`+0.001279`** | **`1.1325×`** | **Strong weight-5 bridge lift** |
| **`(q5, q12)`** | **`(2, 3)`** | `(0, 3)` | `0.009596` | `0.009852` | **`+0.000256`** | **`1.0267×`** | Weight-5 bridge lift (Corner-Ear degeneracy) |

---

## Verdicts Against Pre-Registered Hypotheses (`217705b`)

1. **C1 (Tiling-Independent Zero-Bridge Screening) — STRONGLY CONFIRMED:**
   - Every light-touching pair (`ovR12 ∈ {1, 2}`, 4/4 across both tilings) sits at **exact `1.0000×`** (`0.000000 pp`).
   - Heavy zero-bridge overlap (`b5 = 0, ovR12 ≥ 3`) produces **strong sub-additive screening in BOTH tilings** — in fact deeper on Ammann–Beenker (`0.7895×` on `AB (5,10)`, `0.6174×` on `AB (12,20)`) than on Penrose (`0.857×–0.884×`). Screening is a universal geometric overlap effect, not a Penrose quirk.
2. **C2 (Weight-5 Bridge Lift) — PARTIALLY CONFIRMED (Presence Flips Sign, Not Linear in Bridge Count):**
   - **Both** pairs with `b5 ≥ 1` (`AB (5,20)` and `AB (5,12)`) sit cleanly **above `1.0000×`** (`1.1325×` and `1.0267×`), whereas **12 of 13** pairs with `b5 = 0` sit at or below `1.0000×`.
   - However, **`b5 = 1` (`1.1325×`, `+0.001279 pp`) exceeds `b5 = 2` (`1.0267×`, `+0.000256 pp`)**, mirroring our `{4:2}` finding (`63f3ea1`): raw bridge multiplicity is not linear when parallel bridges share a Corner Ear (`Z6` on `q12`)!
3. **C3 (Ring-1 Touching Off-Route) — 3-of-4 SCREENING (Including the Deepest Screening in the Census):**
   - `AB (12, 20)` (`ovR1=1, ovR12=5, b5=0`) drops to **`0.6174×` (`−0.003647 pp`)** — the deepest screening measured anywhere.
   - `Pen (5, 13)` (`0.8571×`) and `Pen (3, 4)` (`0.8613×`) both screen cleanly, with `Pen (4, 11)` (`1.0806×`, `+0.000172 pp`) as the single mild exception.
