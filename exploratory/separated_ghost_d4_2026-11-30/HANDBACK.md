# Separated-Control Ghost Dissection — Exact `1.0000×` Calibration Handback

*Branch: `experiment/separated-ghost-d4-2026-11-30`. Pre-registered protocol (`G1`, `G2`, `G3`) frozen before scoring in commit [`bc6a24a`](https://github.com/kekekatie/geometric-impedance/commit/bc6a24a). Exact Known-$t_0$ `(3,3)` bounded decoder (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, 70 full-table + Z-sector spot checks, **0 mismatches**, `max_posterior_difference = 2.22e-16`).*

---

## Executive Verdict: Suspect **G1 (Global Committed Frame `frames[0]`)** Is 100% of the Ghost!

When we remove the global committed-logical MAP frame (`frame = None`, exact unframed Bayesian marginal) **and** subtract the zero-erasure background archive gain $G(\varnothing)$ via exact inclusion–exclusion:
$$\Delta G_{AB}^{\text{true}} = \bigl[G(A, B) - G(\varnothing)\bigr] - \Bigl(\bigl[G(A) - G(\varnothing)\bigr] + \bigl[G(B) - G(\varnothing)\bigr]\Bigr), \qquad R_{AB}^{\text{true}} = \frac{G(A, B) - G(\varnothing)}{\bigl[G(A) - G(\varnothing)\bigr] + \bigl[G(B) - G(\varnothing)\bigr]},$$
**both Separated Controls collapse to an exact `1.0000×` (`0.000000 pp` excess to six decimal places!) across both tilings:**

| Pair (`ovR12 = 0`, Known $t_0$) | Decoder Mode | Zero-Erasure $G(\varnothing)$ (`pp`) | Raw $R_{AB}$ (Raw $\Delta G$) | Net $G_A^{\text{net}} + G_B^{\text{net}}$ (`pp`) | Net $G_{AB}^{\text{net}}$ (`pp`) | **True $\Delta G_{AB}^{\text{true}}$ (`pp`)** | **True $R_{AB}^{\text{true}}$** |
|---|---|---:|---:|---:|---:|---:|---:|
| **`Pen_sep`** `(q9, q11)` | `framed` (`frames[0]`) | `+0.000069` | `1.0897×` (`+0.000644`) | `0.007037` | `0.007750` | `+0.000712` | `1.1012×` |
| **`Pen_sep`** `(q9, q11)` | **`unframed` (`None`)** | `+0.007003` | `0.6440×` (`−0.007003`) | `0.005664` | **`0.005664`** | **`+0.000000`** | **`1.0000×`** |
| **`AB_sep`** `(q12, q18)` | `framed` (`frames[0]`) | `+0.000000` | `1.2658×` (`+0.001279`) | `0.004814` | `0.006094` | `+0.001279` | `1.2658×` |
| **`AB_sep`** `(q12, q18)` | **`unframed` (`None`)** | `+0.005758` | `0.6797×` (`−0.005758`) | `0.006461` | **`0.006461`** | **`−0.000000`** | **`1.0000×`** |

---

## Plain-English Mechanism (Why the Microscope Now Reads Exact Zero)

1. **Why raw `unframed` looked sub-additive (`0.644×` / `0.680×`):** Without `frames[0]`, the patch has a positive zero-erasure background archive gain $G(\varnothing) = +0.007003\text{ pp}$ (`Pen_d4_mid`) and $+0.005758\text{ pp}$ (`AB_2scar`). Computing $G(A, B) - [G(A) + G(B)]$ without subtracting $G(\varnothing)$ double-counts $G(\varnothing)$, producing a raw offset equal to **literally $-G(\varnothing)$ to six decimal places** (`−0.007003 pp` and `−0.005758 pp`). Once $G(\varnothing)$ is subtracted, the true physical interaction between separated scars is **`0.000000 pp` (`1.0000×`)** in both tilings!
2. **Why `framed` produced the `1.090×` / `1.266×` ghost (Suspect G1 Confirmed):** Conditioning on the single global committed-logical MAP frame bit `frames[0]` suppresses $G(\varnothing)$ to `~0`, but couples the two spatially disjoint scars globally through `frames[0]` — injecting a `+0.000712 pp` (`1.1012×`, Penrose) / `+0.001279 pp` (`1.2658×`, AB) artifact (`from_thick = +693.3%` on `Pen_sep`, `+110.0%` on `AB_sep`).
3. **Suspects G2 & G3 Ruled Out:** Under `unframed` + $G(\varnothing)$-subtraction, higher-weight bridges ($w \ge 7$) and split-site "1+1" `thin` confusion contribute **`0.000000 pp`**.

---

## Calibrated Three-Layer Microscope for Experiments #1 and #2

Going into **#1 (Mixed Defect Types / "Sames & Similars")** and **#2 (Dynamic Propagation / Motion)**, any two-scar coupling now decomposes cleanly into three calibrated layers:
1. **Shared-clock timing floor (`~0.00028 pp`):** Isolated by comparing Unknown $t_0$ vs. Known $t_0$.
2. **Global committed-frame artifact (`+0.00071` to `+0.00128 pp`):** Isolated by comparing `framed` vs. `unframed` (`frame = None`).
3. **Pure physical scar-to-scar coupling:** Measured by **Known-$t_0$ + `unframed` + $G(\varnothing)$-subtracted $R_{AB}^{\text{true}}$**, where spatially separated controls sit at an **exact `1.0000×` (`0.000000 pp`) zero floor**.
