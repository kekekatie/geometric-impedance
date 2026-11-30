# Mixed Defect Species ("Sames & Similars") on `d=(4,4)` — Handback

*Branch: `experiment/mixed-species-d4-2026-11-30`. Pre-registered protocol (`S1`, `S2`, `S3`) frozen before scoring in commit [`7eaad8b`](https://github.com/kekekatie/geometric-impedance/commit/7eaad8b). Calibrated `unframed` (`frame = None`) + $G(\varnothing)$-subtracted `(3,3)` bounded decoder (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, **560 full-table spot checks**, **0 mismatches**, `max_posterior_difference = 2.22e-16`).*

---

## Complete Species Force Matrix (Exact `1.0000×` Calibrated Microscope)

| Pair (`n`) | Regime | **Same-Species (`X_A + X_B`) Known $t_0$**: $R^{\text{true}}$ ($\Delta G^{\text{true}}$, `pp`) | Same-Species (`X_A + X_B`) Unknown $t_0$: $R^{\text{true}}$ ($\Delta G^{\text{true}}$) | **Opposite-Species (`X_A + Z_B`) Known $t_0$**: $R_{\text{cross}}$ ($\Delta G_{\text{cross}}$) | **Opposite-Species (`X_A + Z_B`) Unknown $t_0$**: $R_{\text{cross}}$ ($\Delta G_{\text{cross}}$) |
|---|---|---:|---:|---:|---:|
| **`Pen_sep`** `(q9,q11)` *(from `15121ec`)* | Separated (`ovR12=0`, 0 bridges) | **`1.0000×`** (`+0.000000`) | — | — | — |
| **`AB_sep`** `(q12,q18)` *(from `15121ec`)* | Separated (`ovR12=0`, 0 bridges) | **`1.0000×`** (`−0.000000`) | — | — | — |
| **`Pen_touch`** `(q3,q9)` (`26`) | Lightcone-Touch (`ovR12=3`, 0 bridges) | **`0.8841×`** (`−0.001098`) | `0.9145×` (`−0.000747`) | **`1.0000×`** (`+0.000000`) | **`1.0090×`** (`+0.000043`) |
| **`AB_touch`** `(q5,q12)` (`31`) | Lightcone-Touch (`ovR12=3`, 2× w5 bridges) | **`1.0267×`** (`+0.000256`) | `1.0359×` (`+0.000312`) | **`1.0000×`** (`+0.000000`) | **`1.0451×`** (`+0.000200`) |
| **`Pen_coll`** `(q4,q5)` (`26`) | Same-Route Collision ($d_X^{\text{er}} = 2$) | **`90.64×`** (`+0.181561`) | `100.49×` (`+0.181003`) | **`1.0000×`** (`+0.000000`) | **`1.0536×`** (`+0.000051`) |
| **`AB_coll`** `(q10,q20)` (`31`) | Same-Route Collision ($d_X^{\text{er}} = 2$) | **`13.22×`** (`+0.177531`) | `13.99×` (`+0.176971`) | **`1.0000×`** (`+0.000000`) | **`1.0355×`** (`+0.000320`) |

---

## Verdicts Against Pre-Registered Predictions (`7eaad8b`)

1. **S1 (Exact Spatial Species Selectivity) — CONFIRMED 4-for-4:**
   Under Known $t_0$ (`unframed`), opposite-species pairs ($X_A + Z_B$) exhibit **exact zero spatial cross-talk** (`R_cross = 1.0000×`, `dG_cross = +0.000000 pp`) on all four pairs—even when placed on the exact same collision route where same-species scars explode to **`90.64×`** (`Pen_coll`) and **`13.22×`** (`AB_coll`).
2. **S2 (Clock-Mediated Cross-Species Coupling) — CONFIRMED 4-for-4:**
   Turning on the shared unknown onset clock $t_0 \in \{1, 2\}$ couples **every single opposite-species pair** positively (`+0.90%` on `Pen_touch`, `+4.51%` on `AB_touch`, `+5.36%` on `Pen_coll`, `+3.55%` on `AB_coll`). Scar B's $Z$-sector checks act as a timing beacon that sharpens onset inference for Scar A's `logical_Z` decoding. **Space is strictly species-selective; shared time is species-blind.**
3. **S3 (Pure Spatial Same-Species Hierarchy) — CONFIRMED + NEW SCREENING REGIME:**
   With the global committed-frame artifact (`15121ec`) removed, pure spatial same-species coupling ($X_A + X_B$, Known $t_0$) resolves **four clean physical regimes**:
   - **Ring-2 Overlap Screening (`Pen_touch`, 0 bridges):** **`0.8841×`** (`−0.001098 pp`) — overlapping Ring-2 lightcones without a shared logical bridge partially screen each other (sub-additive).
   - **Separated Controls (`Pen_sep`, `AB_sep`):** **`1.0000×`** (`0.000000 pp`) — exact non-interacting zero floor.
   - **Weight-5 Logical Bridge (`AB_touch`, 2× w5 bridges):** **`1.0267×`** (`+0.000256 pp`) — positive pure-$k=2$ bridge amplification overcoming screening.
   - **Same-Route Collision (`Pen_coll`, `AB_coll`):** **`90.64×`** / **`13.22×`** (`+0.1816` / `+0.1775 pp`) — massive $k=1$ re-ignition when $d_X^{\text{er}}$ drops to `2`.
