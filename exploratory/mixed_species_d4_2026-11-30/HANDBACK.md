# Mixed Defect Species ("Sames & Similars") on `d=(4,4)` — Handback & Astra Micro-Checks

*Branch: `experiment/mixed-species-d4-2026-11-30`. Pre-registered protocol (`S1`, `S2`, `S3`) frozen before scoring in commit [`7eaad8b`](https://github.com/kekekatie/geometric-impedance/commit/7eaad8b). Calibrated `unframed` (`frame = None`) + $G(\varnothing)$-subtracted `(3,3)` bounded decoder (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, **0 mismatches** across all full-table spot checks, `max_posterior_difference <= 2.22e-16`).*

> **Core Mechanism:** *"B can have nothing to say about A’s answer once the time is known, yet still help decide A’s answer by telling us what time it was."* — GPT-6.2 Astra

---

## 1. Complete Species Force Matrix (Known-Onset, Unframed, Background-Corrected Interaction)

| Pair (`n`) | Regime | **Known-Onset, Unframed, Background-Corrected Same-Species (`X_A + X_B`)**: Excess $\Delta G^{\text{true}}$ (`pp`), Ratio $R^{\text{true}}$ | Unknown-$t_0$ Same-Species (`X_A + X_B`): $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Known-$t_0$ Opposite-Species (`X_A + Z_B`)** *(Algebraic Zero)*: $\Delta G_{\text{cross}}$ ($R_{\text{cross}}$) | **Unknown-$t_0$ Opposite-Species (`X_A + Z_B`)** *(Shared-Clock Beacon)*: $\Delta G_{\text{cross}}$ ($R_{\text{cross}}$) |
|---|---|---:|---:|---:|---:|
| **`Pen_sep`** `(q9,q11)` *(from `15121ec`)* | Separated (`ovR12=0`, 0 bridges) | **`+0.000000 pp`** (`1.0000×`) | — | — | — |
| **`AB_sep`** `(q12,q18)` *(from `15121ec`)* | Separated (`ovR12=0`, 0 bridges) | **`−0.000000 pp`** (`1.0000×`) | — | — | — |
| **`Pen_touch`** `(q3,q9)` (`26`) | Lightcone-Touch (`ovR12=3`, 0 bridges) | **`−0.001098 pp`** (`0.8841×`) | `−0.000747 pp` (`0.9145×`) | **`+0.000000 pp`** (`1.0000×`) | **`+0.000043 pp`** (`1.0090×`) |
| **`AB_touch`** `(q5,q12)` (`31`) | Lightcone-Touch (`ovR12=3`, 2× w5 bridges) | **`+0.000256 pp`** (`1.0267×`) | `+0.000312 pp` (`1.0359×`) | **`+0.000000 pp`** (`1.0000×`) | **`+0.000200 pp`** (`1.0451×`) |
| **`Pen_coll`** `(q4,q5)` (`26`) | Same-Route Collision ($d_X^{\text{er}} = 2$) | **`+0.181561 pp`** (`90.64×`) | `+0.181003 pp` (`100.49×`) | **`+0.000000 pp`** (`1.0000×`) | **`+0.000051 pp`** (`1.0536×`) |
| **`AB_coll`** `(q10,q20)` (`31`) | Same-Route Collision ($d_X^{\text{er}} = 2$) | **`+0.177531 pp`** (`13.22×`) | `+0.176971 pp` (`13.99×`) | **`+0.000000 pp`** (`1.0000×`) | **`+0.000320 pp`** (`1.0355×`) |

---

## 2. Verdicts Against Pre-Registered Predictions (`7eaad8b`)

1. **S1 (Algebraic Spatial Decoupling of Opposite Species) — CONFIRMED 4-for-4:**
   At Known $t_0$, B's $Z$-sector likelihood multiplies both `logical_Z` hypotheses by the exact same positive factor $r > 0$, cancelling algebraically from $p_0 / (p_0 + p_1)$. Full-table spot checks confirm exact `0.000000 pp` (`1.0000×`) across all four pairs—even on Same-Route Collisions (`Pen_coll`, `AB_coll`).
2. **S2 (Second Sector Influences Verdict Through Shared Unknown Time) — CONFIRMED 4-for-4:**
   Hiding $t_0 \in \{1, 2\}$ breaks that cancellation: B's $Z$-sector likelihood weights round 1 vs. round 2 differently, producing a positive cross-species archive gain on all four pairs (`+0.000043 pp` to `+0.000320 pp`, `+0.90%` to `+5.36%`).
3. **S3 (Same-Species Spatial Ordering) — PARTIALLY SUPPORTED (Unexpected Sub-Additive Screening on `Pen_touch`):**
   - **Prediction miss flagged explicitly:** The frozen protocol predicted `Separated ≤ Pen_touch < AB_touch`. The measured order begins **`Pen_touch (0.8841×) < Separated (1.0000×)`** (`−0.001098 pp`), revealing unexpected sub-additive screening on the touching Penrose pair. The remainder of the ordering held (`Separated 1.0000× < AB_touch 1.0267× ≪ Collisions`).
   - **Cross-tiling collision universality:** Both Same-Route Collisions produced **roughly `+0.18 pp` of excess archive gain** (`+0.18156 pp` on Penrose vs. `+0.17753 pp` on AB—within **2.3%** of each other!). Penrose's larger multiplier (`90.64×` vs. `13.22×`) reflects its ~7× smaller background-subtracted additive baseline (`~0.00203 pp` vs. `~0.01453 pp`), not a stronger collision.

---

## 3. Astra Micro-Check 1: Per-Config Zero Check on Separated Controls (`Pen_sep`, `AB_sep`)

Folding the exact zero-erasure background $g_\varnothing(\text{cid})$ into every matched configuration under unframed Known-$t_0$ (`dg_corr(cid) = [g_AB(cid) + g_0(cid)] - [g_A(cid) + g_B(cid)]`) distinguishes **net aggregate zero** from **every-history zero**:

| Pair | Total Configs | Exact-Zero Configs | Nonzero Configs | Positive (`shared_boundary_qubit`) | Negative (`split_A_B`) | **Net $\Delta G^{\text{true}}$** |
|---|---:|---:|---:|---:|---:|---:|
| **`Pen_sep`** `(q9, q11)` | 74,306 | 74,288 | **18** | **9 configs** (`+0.000618 pp`) | **9 configs** (`−0.000618 pp`) | **`+0.000000 pp`** |
| **`AB_sep`** `(q12, q18)` | 106,031 | 106,013 | **18** | **9 configs** (`+0.000256 pp`) | **9 configs** (`−0.000256 pp`) | **`+0.000000 pp`** |

**Finding:** In **both** tilings, the `0.000000 pp` separated-control zero is **not** zero on every single history—it is an exact **9-vs.-9 symmetric cancellation** between 9 positive `shared_boundary_qubit` configs and 9 negative `split_A_B` configs (with >99.97% of all configs identically zero). This cleanly separates the **net aggregate zero** of separated controls from the **algebraic zero** of opposite species at Known $t_0$.

---

## 4. Astra Micro-Check 2: Timing-Beacon Replay (`Pen_touch`, `AB_touch`)

Splitting `thin` and `thick` separately under Unknown-$t_0$ unframed decoding (`X_A` alone vs. `X_A + Z_B`) proves **100% of the cross-species gain comes from `thick` reading B's archived clock beacon**, with **literally zero flips in `thin`**:

| Pair | `d_thick` (`pp`) | `d_thin` (`pp`) | `dG_cross = d_thick − d_thin` | `thick` Verdict Flips | `thin` Verdict Flips |
|---|---:|---:|---:|---|---|
| **`Pen_touch`** `(q3, q9)` | **`+0.000043`** (`100%`) | **`+0.000000`** (`0%`) | `+0.000043 pp` | `0.0→1.0`: **40**, `1.0→0.0`: 35, `0.5→1.0`: 6, `0.5→0.0`: 6 | **None (`0`)** |
| **`AB_touch`** `(q5, q12)` | **`+0.000200`** (`100%`) | **`+0.000000`** (`0%`) | `+0.000200 pp` | `0.0→1.0`: **49**, `1.0→0.0`: 24 | **None (`0`)** |

### Concrete Timing-Beacon Witness Histories (`AB_touch`, `qA=5, qB=12`, `thick`)

1. **Witness `cid=934`** (`faults = [X0@t1, X3@t1]`, true `onset = 2`, `vxA = 0, vzB = 1`, `truth = 0`):
   - **Before B (`X_A` alone):** No Z-sector clock clue (`r1/r2 = 1.0`). The X-sector assigns `P(t0 = 1) = 0.9970`, `P(t0 = 2) = 0.0030` → predicts **`label = 1`** (`p0 = 0.0040, p1 = 0.9960`, **WRONG**).
   - **After B (`X_A + Z_B`):** B's $Z$-sector checks yield **`r_B(t0=1) / r_B(t0=2) = 0.0010`** (making round 2 **1,000× more plausible** than round 1!). Onset posterior flips to **`P(t0 = 2) = 0.7502`** → A's verdict flips to **`label = 0`** (`p0 = 0.5010, p1 = 0.4990`, **RIGHT**).
2. **Witness `cid=491`** (`faults = [X0@t0, X6@t1]`, true `onset = 1`, `vxA = 1, vzB = 1`, `truth = 1`):
   - **Before B (`X_A` alone):** `P(t0 = 1) = 0.7490` → predicts **`label = 0`** (`p0 = 0.5010, p1 = 0.4990`, **WRONG**).
   - **After B (`X_A + Z_B`):** B's $Z$-sector checks yield **`r_B(t0=1) / r_B(t0=2) = 998.0`** (~1,000:1 for round 1!) → `P(t0 = 1) = 0.9997` → A's verdict flips to **`label = 1`** (`p0 = 0.3347, p1 = 0.6653`, **RIGHT**).
