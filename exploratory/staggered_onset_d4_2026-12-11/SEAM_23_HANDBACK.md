# One-Beat Archive/Live Seam (`(2, 3)` vs. `(3, 2)`) & `Pen_coll` Symmetry Forensic — Handback

*Branch: `experiment/staggered-onset-d4-2026-12-11`. Pre-registered protocol (`S1`, `S2`, `S3`) frozen before scoring in commit [`fce7455`](https://github.com/kekekatie/geometric-impedance/commit/fce7455). Exact Known-$(t_A, t_B)$, unframed, background-corrected `X_A + X_B` `(3,3)` bounded decoder (`Indexed2Staggered`, `nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, **48 full-table spot checks**, **0 mismatches**, `max_posterior_difference = 0.0`).*

---

## 1. S1 — Complete Archive vs. Seam Arrow-of-Time Lineup

| Pair (`n`) | Archive 1-Beat: `(1,2)−(2,1)` *(from `f6097b0`)* | **Seam 1-Beat: `(2,3)`** $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Seam 1-Beat: `(3,2)`** $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Seam 1-Beat: $\Delta_{\text{arrow}}^{\text{seam}} = (2,3)−(3,2)$** | Seam 2-Beat: $\Delta_{\text{arrow}} = (1,3)−(3,1)$ *(from `6d8ea46`)* |
|---|---:|---:|---:|---:|---:|
| **`Pen_coll`** `(q4,q5)` (`26`) | `+0.000000 pp` | **`−0.000206`** (`0.864×`) | **`−0.000275`** (`0.818×`) | **`+0.000069 pp`** | `+0.000137 pp` |
| **`Pen_touch`** `(q3,q9)` (`26`) | `+0.000000 pp` | **`−0.000069`** (`0.987×`) | **`+0.000000`** (`1.000×`) | **`−0.000069 pp`** | `−0.000069 pp` |
| **`AB_coll2`** `(q10,q12)` (`31`) | `+0.000000 pp` | **`+0.000384`** (`1.038×`) | **`+0.000128`** (`1.024×`) | **`+0.000256 pp`** | `+0.000192 pp` |
| **`AB_touch`** `(q5,q12)` (`31`) | `+0.000000 pp` | **`+0.000384`** (`1.075×`) | **`+0.000256`** (`1.051×`) | **`+0.000128 pp`** | `+0.000128 pp` |

**Verdict on S1:** One beat (`(2, 3)` vs. `(3, 2)`) is **completely sufficient** to break aggregate order symmetry **4-for-4** once it crosses the `t=2 / t=3` archive/live seam, preserving the **exact same sign** as `(1, 3) − (3, 1)` on every pair:
- Both touching pairs (`Pen_touch`: `−0.000069 pp`, `AB_touch`: `+0.000128 pp`) match their `(1, 3) − (3, 1)` asymmetries **identically to six decimal places**.
- Placing the archived scar directly on the `t=2` seam halves `Pen_coll`'s asymmetry (`+0.000137 → +0.000069 pp`) while increasing `AB_coll2`'s asymmetry (`+0.000192 → +0.000256 pp`).

---

## 2. S2 — $k=1$ Collision Cliff & `AB_touch` Seam Peak (Separate $k=1$ vs. Total Reporting)

| Pair | Archive Staggered `(1,2)/(2,1)`: **$k=1$** / Total $\Delta G^{\text{true}}$ | Seam 1-Beat `(2,3)` / `(3,2)`: **$k=1$** / Total $\Delta G^{\text{true}}$ | Seam 2-Beat `(1,3)` / `(3,1)`: **$k=1$** / Total $\Delta G^{\text{true}}$ | Both Live `(3,3)`: **$k=1$** / Total $\Delta G^{\text{true}}$ |
|---|---|---|---|---|
| **`Pen_coll`** `(q4,q5)` | **`+0.205762`** / `+0.273457 pp` | **`0.000000`** / `−0.000206`, `−0.000275 pp` | **`0.000000`** / `−0.000343`, `−0.000481 pp` | **`0.000000`** / `−0.000618 pp` |
| **`AB_coll2`** `(q10,q12)` | **`+0.191733`** / `+0.268759 pp` | **`0.000000`** / `+0.000384`, `+0.000128 pp` | **`0.000000`** / `+0.000768`, `+0.000576 pp` | **`0.000000`** / `+0.000192 pp` |
| **`AB_touch`** `(q5,q12)` | `0.000000` / `+0.000512 pp` | `0.000000` / **`+0.000384`**, `+0.000256 pp` | `0.000000` / **`+0.000640`**, `+0.000512 pp` | `0.000000` / `+0.000064 pp` |

**Verdict on S2:**
- **Razor-sharp $k=1$ cliff confirmed:** The `+0.205762 pp` (`Pen_coll`) and `+0.191733 pp` (`AB_coll2`) $k=1$ collision portions drop to **exact `0.000000 pp`** at `(2, 3)` and `(3, 2)` as well as `(1, 3)`, `(3, 1)`, and `(3, 3)`.
- **`AB_touch` seam peak confirmed:** `(2, 3) = +0.000384 pp` (`1.075×`) remains `1.5×` above Both Past `(1, 1)` (`+0.000256 pp`) and `6×` above Both Live `(3, 3)` (`+0.000064 pp`), with `(1, 3) = +0.000640 pp` (`1.122×`) as the global maximum of the entire 3×3 matrix.

---

## 3. S3 — Why Nominally Symmetric `Pen_coll (q4, q5)` Broke Symmetry Across the Seam

Exact per-configuration forensic lineup on `Pen_coll (q4, q5)` across all `74,306` ordinary-fault configurations:

| Contrast | Nonzero Fault Configs | Gross Positive (`+pp`) | Gross Negative (`−pp`) | **Net (`pp`)** | Top Distinguishing Fault Families (`q4` on `Z3,Z5` vs. `q5` on `Z5,Z6`) |
|---|---:|---:|---:|---:|---|
| **`arrow13_dG`** `(1,3)−(3,1)` | **`155`** | `78` (`+0.004600`) | `77` (`−0.004463`) | **`+0.000137`** | `X5(Z5,Z6)+X7(Z3)`: **12 cfgs (`+0.000858`)** vs. `X4(Z3,Z5)+X18(Z6)`: **9 cfgs (`−0.000652`)** |
| **`arrow23_dG`** `(2,3)−(3,2)` | **`160`** | `81` (`+0.004463`) | `79` (`−0.004394`) | **`+0.000069`** | `X5(Z5,Z6)+X7(Z3)`: **12 cfgs (`+0.000790`)** vs. `X4(Z3,Z5)+X18(Z6)`: **9 cfgs (`−0.000618`)** |

**Plain-English Mechanism:**
Although `q4` (`Z3, Z5`) and `q5` (`Z5, Z6`) share identical *Ring-1* roles (`Bulk+MidYard` + `Bulk+MidYard`), **the aperiodic Penrose patch does not have reflection symmetry between `Z3` (`q4`'s exit face) and `Z6` (`q5`'s exit face)**! Across both `(1, 3)−(3, 1)` and `(2, 3)−(3, 2)`, the leading opposing pair of fault families is **asymmetric in count**:
- `X5(Z5, Z6) + X7(Z3)` (erased `q5` paired with `q4`'s smooth exit `q7`) contributes **`12` fault configurations** (`+0.000858 pp` at `(1,3)` / `+0.000790 pp` at `(2,3)`),
- whereas its mirror partner `X4(Z3, Z5) + X18(Z6)` (erased `q4` paired with `q5`'s smooth exit `q18`) contributes only **`9` fault configurations** (`−0.000652 pp` / `−0.000618 pp`).

Inside the archive (`(1,2)` vs. `(2,1)`), round-exchange symmetry still cancels the aggregate Seesaw to `0.000000 pp`. Once one scar crosses into the live window (`t = 3`), that aperiodic `Z3`-vs.-`Z6` neighborhood asymmetry surfaces cleanly in the net score (`+0.000137 pp` at `(1,3)`, `+0.000069 pp` at `(2,3)`).
