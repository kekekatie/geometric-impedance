# Pre-Registered Protocol: Staggered Onset Times ($t_{0,A} \ne t_{0,B}$) on `d=(4,4)` Aperiodic Patches

*Branch: `experiment/staggered-onset-d4-2026-12-11`. Frozen before any staggered-onset scoring. Uses our calibrated **known-onset, unframed, background-corrected** `(3,3)` bounded decoder (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, `0` full-table mismatches).*

---

## 1. Scientific Question
All previous two-scar experiments on `d=(4,4)` forced simultaneous erasure onset ($t_{0,A} = t_{0,B} \in \{1, 2\}$). Here we unlock all **4 ordered onset pairs $(t_{0,A}, t_{0,B}) \in \{(1,1), (2,2), (1,2), (2,1)\}$** to test true temporal dynamics:
1. **Causal Ordering Asymmetry (A-before-B vs. B-before-A):** On asymmetric scar pairs, does breaking scar A at round 1 and scar B at round 2 `(1, 2)` produce a different interaction than breaking scar B first and scar A second `(2, 1)`?
2. **Staggered vs. Simultaneous Coupling:** Does separating two erasures across different rounds `(1, 2)` / `(2, 1)` weaken, preserve, or amplify their spatial interaction relative to simultaneous loss `(1, 1)` / `(2, 2)`?

---

## 2. Exact Timing-Matched Interaction Metric
For each ordered onset pair $(t_A, t_B) \in \{1, 2\}^2$, we match single-scar baselines $G_A(t_A)$ and $G_B(t_B)$ at their exact onset rounds and subtract the unframed zero-erasure background $G(\varnothing)$:
$$\Delta G^{\text{true}}(t_A, t_B) = \bigl[G_{AB}(t_A, t_B) - G(\varnothing)\bigr] - \Bigl(\bigl[G_A(t_A) - G(\varnothing)\bigr] + \bigl[G_B(t_B) - G(\varnothing)\bigr]\Bigr),$$
$$R^{\text{true}}(t_A, t_B) = \frac{G_{AB}(t_A, t_B) - G(\varnothing)}{\bigl[G_A(t_A) - G(\varnothing)\bigr] + \bigl[G_B(t_B) - G(\varnothing)\bigr]}.$$
From the 2×2 timing matrix we extract:
- **Causal Ordering Asymmetry:** $\Delta_{\text{order}} = \Delta G^{\text{true}}(1, 2) - \Delta G^{\text{true}}(2, 1)$.
- **Staggering Shift:** $\Delta_{\text{stagger}} = \frac{1}{2}[\Delta G^{\text{true}}(1,2) + \Delta G^{\text{true}}(2,1)] - \frac{1}{2}[\Delta G^{\text{true}}(1,1) + \Delta G^{\text{true}}(2,2)]$.
- We also evaluate the **Independent-Unknown-Clocks** decoder (`(tA, tB) ∈ {1,2}²` with flat prior `1/4` each) alongside the 4 known-onset cells.

---

## 3. Target Pairs Across Both Tilings (4 Pairs = 16 Ordered Timing Cells)
- **`Pen_coll (q4, q5)`** on `Pen_d4_mid` (`n=26`): Symmetric Same-Route Collision (`Bulk+MidYard` + `Bulk+MidYard`, `(m1,m2)=(1,1)`).
- **`Pen_touch (q3, q9)`** on `Pen_d4_mid` (`n=26`): Asymmetric Ring-2 Screening pair (`Bulk+MidYard` + `Bulk+CornerEar`, `b5=0`).
- **`AB_coll2 (q10, q12)`** on `AB_2scar` (`n=31`): Asymmetric Same-Route Collision (`Bulk+MidYard` `m=1` + `Bulk+CornerEar` `m=2`).
- **`AB_touch (q5, q12)`** on `AB_2scar` (`n=31`): Asymmetric Weight-5 Bridge pair (`Bulk+MidYard` + `Bulk+CornerEar`, `b5=2`).

---

## 4. Pre-Registered Directional Hypotheses
- **D1 (Collision $k=1$ Persistence Across Staggered Times):** Because `thin` only observes the cumulative boundary parity `bz = d0 ^ d1 ^ d2` plus live rounds `3, 4`, two colliding erasures at `(1, 2)` or `(2, 1)` still leave the same $d_X^{\text{er}}=2$ weight-2 logical ambiguity in `thin`; therefore, `Pen_coll` and `AB_coll2` will retain large $k=1$ collision excess (`~+0.10–0.18 pp`) even when staggered!
- **D2 (Staggered vs. Simultaneous Attenuation in $k=2$):** Separating the two erasures in time (`(1, 2)` / `(2, 1)`) gives `thick` an extra distinguishing round between Scar A and Scar B, potentially shifting the $k=2$ interaction ($\Delta_{\text{stagger}} \ne 0$) on collisions and touching pairs.
- **D3 (Causal Ordering Asymmetry $\Delta_{\text{order}}$):** On the symmetric control `Pen_coll (q4, q5)`, $\Delta_{\text{order}} \approx 0$; on the asymmetric MidYard+CornerEar pairs (`AB_coll2`, `AB_touch`, `Pen_touch`), any nonzero $\Delta_{\text{order}}$ directly measures whether breaking the MidYard first vs. Corner Ear first is dynamically asymmetric.
