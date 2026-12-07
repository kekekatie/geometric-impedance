# Penrose Triangle Forensic Lineup & `AB (12, 20)` Bookkeeping Fix — Handback

*Branch: `experiment/touching-census-d4-2026-12-05`. Exact Known-$t_0$, unframed, background-corrected `(3,3)` bounded decoder (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, `74,306` matched ordinary-fault configs with $g_\varnothing(\text{cid})$ folded in, **24 full-table spot checks**, **0 mismatches**, `max_posterior_difference = 0.0`).*

---

## 1. Bookkeeping Fix: `AB_2scar (q12, q20)`

Recomputing exact simple $X$-logical bridge counts and supports directly from the frozen `AB_2scar.json`:
- **Ring-1 Z-faces:** `R1(q12) = {Z5, Z6}`, `R1(q20) = {Z5, Z10}`, **shared Ring-1 face = `{Z5}` (`ovR1 = 1`)**.
- **Exact bridge counts:** **`b4 = 0`**, **`b5 = 0`**, **`b6 = 0`**, **`b7 = 6`**!
- **Weight-7 bridge supports (shortest shared $X$-logicals):**
  - `(11, 12, 14, 17, 20, 21, 22)`, `(11, 12, 15, 17, 20, 21, 22)`, `(11, 12, 18, 19, 20, 21, 22)`,
  - `(12, 13, 14, 17, 20, 21, 22)`, `(12, 13, 15, 17, 20, 21, 22)`, plus 1 additional weight-7 path.
- **Resolution:** The Dec 4 scout (`b5 = 0, b6 = 0, ovR1 = 1, ovR12 = 5`) was correct; the Dec 5 table had a metadata typo (`b6 = 1`) with zero effect on the decoder score. `HANDBACK.md` has been corrected accordingly, making `AB (12, 20) = 0.6174×` an even cleaner pure zero-bridge (`b4 = b5 = b6 = 0`) deep-screening point.

---

## 2. Penrose Triangle Forensic Lineup: `(q3, q4)` → `(q3, q11)` → `(q4, q11)`

On `Pen_d4_mid` (`n = 26`), qubits `q3, q4, q11` form a 3-edge chain `Z4 —[q3]— Z3 —[q4]— Z5 —[q11]— Z8`, and all three pairings share the **exact same two weight-6 bridges**: `(3, 4, 6, 11, 12, 18)` and `(3, 4, 11, 12, 17, 19)`.

### Per-Leg Cancellation Summary (All `74,306` Matched Configs with $g_\varnothing(\text{cid})$ Folded In)

| Triangle Leg | `ovR1` | Nonzero Configs | Spatial Families | Exact `±` Twin Pairs | Gross Positive (`pp`) | Gross Negative (`pp`) | **Net $\Delta G^{\text{true}}$ (`pp`)** | Ratio $R^{\text{true}}$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`(q3, q4)`** *(Screening)* | `1` (`Z3`) | `222` | `41` | `11` | `+0.003931` | `−0.004754` | **`−0.000824`** | **`0.8613×`** |
| **`(q3, q11)`** *(Exact Zero)* | `0` | `184` | `37` | `14` | `+0.003347` | `−0.003347` | **`+0.000000`** | **`1.0000×`** |
| **`(q4, q11)`** *(Mild Lift)* | `1` (`Z5`) | `382` | `74` | `17` | `+0.008874` | `−0.008702` | **`+0.000172`** | **`1.0806×`** |

### Matched Spatial-Family Lineup (Top 15 Families, in `10⁻⁴ pp`)

| Spatial Fault Pair | `(q3, q4)` Screening | `(q3, q11)` Exact Zero | `(q4, q11)` Mild Lift | Mechanism / Symmetry Role |
|---|---:|---:|---:|---|
| `X4(Z3,Z5) + X7(Z3)` | `+0.17` | `+0.17` | **`+6.87`** | Boundary-erasure `g0 = +0.5` lift (turns on at `(4,11)`) |
| `X11(Z5,Z8) + X12(Z8)` | `+0.17` | `+0.17` | **`+6.87`** | Symmetric `q11` partner (`g0 = +0.5`, turns on at `(4,11)`) |
| `X3(Z3,Z4) + X17(Z4,Z10)` | `+6.18` | `0.00` | `+6.18` | Half-logical twin of `X7+X19` |
| `X7(Z3) + X19(Z10)` | `−5.49` | `0.00` | `−6.18` | Exact twin at `(4,11)`; slightly broken (`+0.69`) at `(3,4)` |
| `X7(Z3) + X24(Z12)` | `0.00` | **`−6.18`** | `0.00` | Exact half-logical twin of `X17+X25` at `(3,11)` |
| `X17(Z4,Z10) + X25(Z10,Z12)` | `0.00` | **`+6.18`** | `0.00` | Exact half-logical twin of `X7+X24` at `(3,11)` |
| `X3(Z3,Z4) + X19(Z10)` | `+5.49` | `0.00` | `+6.01` | Exact twin of `X7+X17` |
| `X7(Z3) + X17(Z4,Z10)` | `−5.49` | `+0.17` | `−6.01` | Exact twin of `X3+X19` |
| `X3(Z3,Z4) + X12(Z8)` | `0.00` | `0.00` | `+5.49` | Turns on at `(4,11)`, paired with `X12+X14` (`−5.49`) |
| `X5(Z5,Z6) + X21(Z9)` | `0.00` | `0.00` | `+5.49` | Turns on at `(4,11)`, paired with `X7+X14` (`−5.49`) |
| `X7(Z3) + X14(Z6,Z9)` | **`−5.49`** | `0.00` | `−5.49` | **Unpaired negative `Z3`-face screening** at `(3,4)` |
| `X12(Z8) + X14(Z6,Z9)` | `0.00` | `0.00` | `−5.49` | Cancels `X3+X12` at `(4,11)` |
| `X13(Z5,Z9) + X18(Z6)` | `0.00` | `0.00` | `+5.49` | Unpaired positive at `5.49` on `(4,11)` |
| `X5(Z5,Z6) + X18(Z6)` | `−0.17` | `0.00` | `−4.98` | Negative counter-term at `(4,11)` |
| `X7(Z3) + X13(Z5,Z9)` | **`−4.98`** | `−2.75` | `−1.37` | **Unpaired negative `Z3`-face screening** at `(3,4)` |

### Plain-English Answer to Astra's Question
**Yes — all three triangle legs sit on top of massive complementary-twin cancellations, and moving the second finger tips that cancellation balance across zero:**
1. **`(q3, q11)` (`1.0000×`)** is **not** silent—it has `184` nonzero configs (`+33.47` vs. `−33.47 × 10⁻⁴ pp`) locked in an exact aggregate cancellation across 14 twin pairs + balanced residuals.
2. **Moving to `(q3, q4)` (`0.8613×`)** brings both scars onto the shared Ring-1 face `Z3`, activating unpaired negative `X7(Z3)` boundary-face families (`X7+X14: −5.49`, `X7+X13: −4.98`, `X6+X7: −3.43 × 10⁻⁴ pp`) that tip the balance negative (`−8.24 × 10⁻⁴ pp`).
3. **Moving to `(q4, q11)` (`1.0806×`)** expands the active set to `382` configs (`+88.74` vs. `−87.02 × 10⁻⁴ pp`, **98.1% cancelled**!) and switches on two massive `+6.87 × 10⁻⁴ pp` boundary-erasure families (`X4+X7` and `X11+X12`, where `g0 = +0.5` while `gA = gB = gAB = 0.0`), nudging the balance just across zero to `+1.72 × 10⁻⁴ pp`.
