# Pre-Registered Protocol: Mixed Defect Species ("Sames & Similars") on `d=(4,4)`

*Branch: `experiment/mixed-species-d4-2026-11-30`. Frozen before any mixed-species scoring. Uses the calibrated `unframed` (`frame = None`) + $G(\varnothing)$-subtracted microscope from `15121ec` (where separated controls sit at exact `1.0000×` / `0.000000 pp`).*

---

## 1. Scientific Question
Do two scars of **opposite CSS species**—an $X$-sector (bit-flip) scar $X_A$ and a $Z$-sector (phase-flip) scar $Z_B$—interact when placed on the exact same collision route or weight-5 bridge pair of a `d=(4,4)` aperiodic patch? Specifically:
1. Do opposite species obey an **exact spatial selection rule** (zero cross-talk when $t_0$ is known)?
2. Does an **unknown shared onset clock** $t_0 \in \{1, 2\}$ still couple opposite species across sectors (Scar B's $Z$-sector syndrome acting as a timing beacon for Scar A's $X$-sector decoding)?
3. Under the calibrated `unframed` + $G(\varnothing)$-subtracted microscope, what is the exact pure-spatial coupling hierarchy for **same-species** pairs ($X_A + X_B$) across Separated, Lightcone-Touching (0 bridges vs. 2× weight-5 bridges), and Same-Route Collision?

---

## 2. Species Decoder Setup (`nd_infer.py` untouched, 0 full-table mismatches)
On `Pen_d4_mid` (`n=26`) and `AB_2scar` (`n=31`), using `p = 0.001`, exhaustive $k \le 2$ ordinary faults, and `frame = None` (`unframed`, calibrated with exact zero-erasure background $G(\varnothing)$):
- **Same-species ($X_A + X_B$):** Free $X$-erasure on both $q_A$ and $q_B$ (no $Z$-erasure); 8 variants $(t_0, v_{X,A}, v_{X,B}) \in \{1,2\} \times \{0,1\}^2$. Compare against $X$-only single-scar baselines $G(X_A)$ and $G(X_B)$ via background-subtracted:
  $$\Delta G^{\text{true}}(X_A, X_B) = G(X_A, X_B) + G(\varnothing) - G(X_A) - G(X_B), \qquad R^{\text{true}}(X_A, X_B) = \frac{G(X_A, X_B) - G(\varnothing)}{[G(X_A) - G(\varnothing)] + [G(X_B) - G(\varnothing)]}.$$
- **Opposite-species ($X_A + Z_B$):** Free $X$-erasure on $q_A$ and free $Z$-erasure on $q_B$; 8 variants $(t_0, v_{X,A}, v_{Z,B}) \in \{1,2\} \times \{0,1\}^2$. Since $Z_B$ alone has $G(Z_B) = G(\varnothing)$ on `logical_Z`, the exact cross-species coupling is:
  $$\Delta G_{\text{cross}}(X_A, Z_B) = G(X_A, Z_B) - G(X_A), \qquad R_{\text{cross}} = \frac{G(X_A, Z_B) - G(\varnothing)}{G(X_A) - G(\varnothing)}.$$
- **Pairs tested (both Unknown $t_0$ and Known $t_0$):**
  - `Pen_touch (q3, q9)` (`ovR12=3`, 0 bridges $\le 6$)
  - `Pen_coll (q4, q5)` (`ovR1=1`, $d_X^{\text{er}}=2$)
  - `AB_touch (q5, q12)` (`ovR12=3`, 2× weight-5 bridges)
  - `AB_coll (q10, q20)` (`ovR1=1`, $d_X^{\text{er}}=2$)

---

## 3. Pre-Registered Predictions
- **S1 (Exact Spatial Species Selectivity):** Under Known $t_0$ (`unframed`), opposite-species pairs ($X_A + Z_B$) yield **exact zero cross-talk**: $\Delta G_{\text{cross}}(X_A, Z_B) = 0.000000\text{ pp}$ ($R_{\text{cross}} = 1.0000\times$) on all four pairs—even on Same-Route Collisions (`Pen_coll`, `AB_coll`).
- **S2 (Clock-Mediated Cross-Species Coupling):** Under Unknown $t_0$ (`unframed`), opposite-species pairs ($X_A + Z_B$) couple **purely via the shared onset clock** ($\Delta G_{\text{cross}}(X_A, Z_B) \ne 0$), because Scar B's $Z$-sector checks sharpen onset inference $t_0$ for Scar A's `logical_Z` decoding.
- **S3 (Calibrated Same-Species Spatial Hierarchy):** Under Known $t_0$ (`unframed`, $G(\varnothing)$-subtracted), same-species pairs ($X_A + X_B$) cleanly separate into: Separated (`1.0000×`, from `15121ec`) $\le$ `Pen_touch` (0 bridges) $<$ `AB_touch` (2× weight-5 bridges) $\ll$ `Pen_coll` / `AB_coll` ($k=1$ re-ignition).
