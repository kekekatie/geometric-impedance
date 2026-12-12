# Paper 5 Technical Verification & Certificates (Items A–E, G, H)

*Branch: `experiment/staggered-onset-d4-2026-12-11`. All certificates computed strictly read-only against the frozen decoder (`nd_infer.py`, `nd_surface.py` untouched) and committed result artifacts. Full machine-readable data saved in `results/paper5_certificates.json`.*

---

## A. Corrected Protocol / Result Commit Ledger & Spot-Check Accounting

| Experiment | Frozen Protocol Commit | Result Commit | Reported Spot Checks | Mismatches | Max Posterior Discrepancy |
|---|---|---|---:|---:|---:|
| Initial staggering (`D1–D3`) | [`93a39aa`](https://github.com/kekekatie/geometric-impedance/commit/93a39aa) | [`f6097b0`](https://github.com/kekekatie/geometric-impedance/commit/f6097b0) | `44` | `0` | `0.0` |
| Within-archive forensic addendum | — | [`5065dcd`](https://github.com/kekekatie/geometric-impedance/commit/5065dcd) (`FORENSIC_ADDENDUM.md`) | `12` | `0` | `0.0` |
| Past/live comparison (`A1–A3`) | [`138139e`](https://github.com/kekekatie/geometric-impedance/commit/138139e) | [`6d8ea46`](https://github.com/kekekatie/geometric-impedance/commit/6d8ea46) | `48` | `0` | `0.0` |
| One-beat seam (`S1–S3`) | [`fce7455`](https://github.com/kekekatie/geometric-impedance/commit/fce7455) | [`98927db`](https://github.com/kekekatie/geometric-impedance/commit/98927db) | `48` | `0` | `0.0` |
| Moving seam (`M1–M3`) | [`212e9a8`](https://github.com/kekekatie/geometric-impedance/commit/212e9a8) | [`5fc0750`](https://github.com/kekekatie/geometric-impedance/commit/5fc0750) | `304` | `0` | `1.11 × 10⁻¹⁶` |
| **Total** | | | **`456`** | **`0`** | **`1.11 × 10⁻¹⁶`** |

**Unique Configurations vs. Repeated Queries:**
- Every spot check compares the fast prefiltered/pre-aggregated decoder directly against an independent brute-force full-table scan (`fullscan=True`) over the entire $w_{\mathrm{dec}} \le 3$ syndrome table (and in `M1–M3`, additionally against a fresh `code.simulate(...)` call).
- The `456` spot checks evaluate **456 distinct `(patch, seam, erasure_family, onset_pair, arm)` queries** (each sampled `cid` checks both `thin` and `thick` arms).
- Because deterministic stride sampling (`cid ∈ {25013, 50026}` on `Pen_d4_mid`; `cid ∈ {25013, 50026, 75039, 100052}` on `AB_2scar`) is reused across runs, the underlying ordinary-fault configurations are revisited across different seams, erasure pairs, and onset combinations (`2` unique ordinary-fault configurations on `Pen_d4_mid` and `4` on `AB_2scar` per erasure family).

---

## B. Zero-Erasure Background Correction & Interaction Metrics

Because compressing more rounds into `thin`'s boundary parity increases the archive's baseline advantage even with zero lost edges, the zero-erasure background $G_{\varnothing}$ changes substantially across seams:

| Patch | Seam `1 \| 2` (`N_arch = 2`) | Seam `2 \| 3` (`N_arch = 3`) | Seam `3 \| 4` (`N_arch = 4`) |
|---|---:|---:|---:|
| **`Pen_d4_mid`** (`n = 26`) | `+0.002334 pp` | `+0.007003 pp` | `+0.016615 pp` |
| **`AB_2scar`** (`n = 31`) | `+0.001919 pp` | `+0.005758 pp` | `+0.013051 pp` |

All reported interactions use the background-corrected excess archive gain and normalized ratio, with every term evaluated at the **same seam** and **timing-matched single-scar baselines** ($G_A(t_A)$ and $G_B(t_B)$):
$$\Delta G^{\mathrm{true}}(t_A, t_B) = G_{AB}(t_A, t_B) - G_A(t_A) - G_B(t_B) + G_{\varnothing},$$
$$R^{\mathrm{true}}(t_A, t_B) = \frac{G_{AB}(t_A, t_B) - G_{\varnothing}}{G_A(t_A) + G_B(t_B) - 2 G_{\varnothing}}.$$

---

## C. Exact Scope of Enumeration & Decoder Conventions

To avoid any ambiguity about what is exhaustive:

1. **Physical time window:** Fixed 5-round window $T = 5$, detector rounds $t \in \{0, 1, 2, 3, 4\}$.
   - Seam `1 | 2`: archived $\{0, 1\}$ ($N_{\mathrm{arch}}=2$), live $\{2, 3, 4\}$ ($N_{\mathrm{live}}=3$).
   - Seam `2 | 3` (baseline): archived $\{0, 1, 2\}$ ($N_{\mathrm{arch}}=3$), live $\{3, 4\}$ ($N_{\mathrm{live}}=2$).
   - Seam `3 | 4`: archived $\{0, 1, 2, 3\}$ ($N_{\mathrm{arch}}=4$), live $\{4\}$ ($N_{\mathrm{live}}=1$).
2. **Decoder enumeration weight:** Both `thin` and `thick` sum exact likelihood weights over all X-sector ordinary-fault combinations of weight $w \le w_{\mathrm{dec}} = 3$ (the untouched `nd_infer.py` / `nd_surface.py` table).
3. **Ordinary-fault scoring ensemble:** Evaluation is exhaustive over the **truncated ordinary-fault ensemble $k \in \{0, 1, 2\}$** (not the unrestricted physical noise distribution $k \ge 3$), at physical error rate $p = 10^{-3}$ ($\text{odds} = p/(1-p) = 1/999$):
   - `Pen_d4_mid`: $n_{\mathrm{pool}} = 385$ fault locations $\Rightarrow (1, 385, 73920) = 74{,}306$ ordinary-fault configurations.
   - `AB_2scar`: $n_{\mathrm{pool}} = 460$ fault locations $\Rightarrow (1, 460, 105570) = 106{,}031$ ordinary-fault configurations.
4. **Normalization over enumerated fault mass:** Each weight-$k$ sector is weighted by $\text{odds}^k$ and normalized by the exact truncated mass
   $$M = 1 + n_{\mathrm{pool}}\,\text{odds} + \binom{n_{\mathrm{pool}}}{2}\,\text{odds}^2.$$
   - `Pen_d4_mid`: $M = \frac{485512}{332667} \approx 1.459453447$.
   - `AB_2scar`: $M = \frac{57893}{36963} \approx 1.566241918$.
5. **Erasure model in the simulator:** An X-sector erasure at qubit $q$ and onset round $t$ is represented by an unknown Pauli-$X$ contribution $e \in \{0, 1\}$ injected at $(q, t)$ (i.e., `("X", q, t)` active with probability $1/2$, inactive with probability $1/2$).
6. **Erasure-bit marginalization convention:** For a single scar, scores average uniformly ($1/2$) over $e \in \{0, 1\}$; for a two-scar pair, scores average uniformly ($1/4$) over $(e_A, e_B) \in \{0, 1\}^2$, and the decoder marginalizes over the same known-onset erasure states.
7. **Tie-credit rule and numerical tolerance:** Posterior $p_0 = w_0 / (w_0 + w_1)$ is declared a tie whenever $|p_0 - 0.5| \le \varepsilon = 10^{-12}$, receiving credit $0.5$; otherwise the maximum-likelihood label receives credit $1.0$ if correct and $0.0$ if wrong.
8. **Archive construction vs. inference timing:** The compressed `thin` archive is constructed strictly by XORing the archived detector rounds into a single boundary parity $b_k = \bigoplus_{r=0}^{N_{\mathrm{arch}}-1} D_{k, r}$ **without** knowing future erasures; known onset times $(t_A, t_B)$ are supplied to both `thin` and `thick` only during inference.

---

## D. Exact Rational Counting Certificate for the $k = 1$ Central Result (`3/2` and `4/3`)

Using exact rational arithmetic (`fractions.Fraction`) over the entire $k=1$ ordinary-fault pool, **every single $k=1$ collision excess is an exact integer multiple of one single-fault credit unit** $u_1 = 100 \cdot \text{odds} / M$:
- **`Pen_d4_mid`:** $u_1 = \frac{100}{999 \cdot (485512/332667)} = 0.068587388159304\text{ pp}$ (exact rational).
- **`AB_2scar`:** $u_1 = \frac{100}{999 \cdot (57893/36963)} = 0.063911008239338\text{ pp}$ (exact rational).

### Complete Fault-by-Round Enumeration

| Pair | $N_{\mathrm{arch}}$ | Cell | Contributing $k=1$ Faults (`credit_diff`) | Active Rounds (Blind Round) | Exact Integer Count | Unrounded $\Delta G_{k=1}^{\mathrm{true}}$ (`pp`) | Exact Ratio |
|---|---:|---|---|---|---:|---:|---:|
| **`Pen_coll`** `(q4,q5)` | `3` | `(1,1)` | `X7@t0 (+1)`, `X7@t2 (+1)` | `{0, 2}` (**blind: `t=1`**) | **`2`** | `0.137174776` | — |
| **`Pen_coll`** `(q4,q5)` | `3` | `(1,2)/(2,1)` | `X7@t0 (+1)`, `X7@t1 (+1)`, `X7@t2 (+1)` | `{0, 1, 2}` (none) | **`3`** | `0.205762164` | **`3/2`** |
| **`Pen_coll`** `(q4,q5)` | `4` | `(2,2)` | `X7@t0 (+1)`, `X7@t1 (+1)`, `X7@t3 (+1)` *(note: `X7@t4 (+1) + MZ15@t4 (-1) = 0`)* | `{0, 1, 3}` (**blind: `t=2`**) | **`3`** | `0.205762164` | — |
| **`Pen_coll`** `(q4,q5)` | `4` | `(2,3)/(3,2)` | `X7@t0 (+1)`, `X7@t1 (+1)`, `X7@t2 (+1)`, `X7@t3 (+1)` *(round 4 cancels to `0`)* | `{0, 1, 2, 3}` (none) | **`4`** | `0.274349553` | **`4/3`** |
| **`AB_coll2`** `(q10,q12)` | `3` | `(1,1)` | `X8@t0 (+1)`, `X8@t2 (+1)` | `{0, 2}` (**blind: `t=1`**) | **`2`** | `0.127822016` | — |
| **`AB_coll2`** `(q10,q12)` | `3` | `(1,2)/(2,1)` | `X8@t0 (+1)`, `X8@t1 (+1)`, `X8@t2 (+1)` | `{0, 1, 2}` (none) | **`3`** | `0.191733025` | **`3/2`** |
| **`AB_coll2`** `(q10,q12)` | `4` | `(2,2)` | `X8@t0 (+1)`, `X8@t1 (+1)`, `X8@t3 (+1)` | `{0, 1, 3}` (**blind: `t=2`**) | **`3`** | `0.191733025` | — |
| **`AB_coll2`** `(q10,q12)` | `4` | `(2,3)/(3,2)` | `X8@t0 (+1)`, `X8@t1 (+1)`, `X8@t2 (+1)`, `X8@t3 (+1)` | `{0, 1, 2, 3}` (none) | **`4`** | `0.255644033` | **`4/3`** |

- **Exactness proof independent of floating-point agreement:** On both tilings, a single bridge-exit qubit (`X7` on `Pen_coll`, `X8` on `AB_coll2`) carries the entire $k=1$ excess with equal rational weight $+1 \cdot u_1$ per rescued archived round. Under simultaneous onset $(t_0, t_0)$, the fault at the onset round $t = t_0$ produces the exact same full space-time detector signature as the paired erasure $(e_A=1, e_B=1)$ (plus its weight-4 logical complement), making `thick` as blind as `thin` on that one round (`N_arch - 1` rescued rounds). Under staggered onset $(t_A \neq t_B)$, no single-round fault can mimic both erasures simultaneously, so `thick` rescues all `N_arch` archived rounds — giving exact integer counts $(N_{\mathrm{arch}}-1, N_{\mathrm{arch}})$ and exact rational ratio $N_{\mathrm{arch}} / (N_{\mathrm{arch}} - 1)$.

---

## E. Exact Derivation of the Two-Fault ($k = 2$) Scoring Quantum

For a $k=2$ ordinary-fault configuration, the prior weight is $\text{odds}^2 / M$. Under two-erasure averaging ($1/4$ over $(e_A, e_B) \in \{0,1\}^2$) and tie credit $1/2$:
- **Smallest atomic single-variant tie step:** $\delta_{\min} = \frac{1}{8} \cdot u_2$, where $u_2 = 100 \cdot \text{odds}^2 / M$ is one **full-configuration $k=2$ credit unit** (net $+1.0$ credit averaged across the 4 erasure states):
  - **`Pen_d4_mid`:** $u_2 = 0.0000686560\text{ pp}$ (rounds to `0.000069 pp`); atomic $1/8$ step $= 0.0000085820\text{ pp}$.
  - **`AB_2scar`:** $u_2 = 0.0000639750\text{ pp}$ (rounds to `0.000064 pp`); atomic $1/8$ step $= 0.0000079969\text{ pp}$.
- **Verification of the Seam `3 | 4` collision residuals:**
  - `Pen_coll` (`−0.000069 pp`) is **exactly $-1.0 \cdot u_2$** (one full-configuration $k=2$ credit unit, i.e., $-8$ atomic $1/8$ steps).
  - `AB_coll2` (`+0.000064 pp`) is **exactly $+1.0 \cdot u_2$** (one full-configuration $k=2$ credit unit, i.e., $+8$ atomic $1/8$ steps).
  - `AB_touch`'s constant seam asymmetry (`+0.000128 pp`) is **exactly $+2.0 \cdot u_2$**, and its archive step (`+0.000256 pp`) is **exactly $+4.0 \cdot u_2$**.

---

## G. Exploratory Follow-Up (Outside Frozen Predictions): `AB_touch` `+0.000256 pp` Decomposition

Per-configuration decomposition of `AB_touch (q5, q12)`'s staggered-minus-simultaneous step $\Delta G^{\mathrm{true}}(\text{stag}) - \Delta G^{\mathrm{true}}(\text{sim}) = +4.0 \cdot u_2 = +0.000256\text{ pp}$ at both $N_{\mathrm{arch}} = 3$ (`(1,2) - (1,1)`) and $N_{\mathrm{arch}} = 4$ (`(2,3) - (2,2)`):

| Seam | Nonzero Configs (`+` / `−`) | Net $k=2$ Units (`pp`) | Leading Spatial Classes Driving the $+4.0 \cdot u_2$ Step |
|---|---:|---:|---|
| **`N_arch = 3`** `(1,2) − (1,1)` | `36` (`20+` / `16−`) | **`+4.0`** (`+0.000256 pp`) | `X3(Z2)+MZ6` (`+2.0`, rounds `(1,0),(1,1)`), `X9(Z3,Z5)+MZ2` (`+2.0`), `X9(Z3,Z5)+MZ6` (`+2.0`), plus `X3(Z2)+X{0,1,11,13}` (`+1` each) partially offset by `X3(Z2)+X12`, etc. |
| **`N_arch = 4`** `(2,3) − (2,2)` | `30` (`17+` / `13−`) | **`+4.0`** (`+0.000256 pp`) | **Exact same leading classes shifted by +1 round:** `X3(Z2)+MZ6` (`+2.0`, rounds `(2,1),(2,2)`), `X9(Z3,Z5)+MZ2` (`+2.0`), `X9(Z3,Z5)+MZ6` (`+2.0`), plus `X3(Z2)+X{11,13,24}` vs. `X3(Z2)+X{12,20}`. |

**Verdict (Exploratory):** The constant $+0.000256\text{ pp}$ ($+4.0 \cdot u_2$) step is **NOT** an accidental coincidence of unrelated terms: at both $N_{\mathrm{arch}} = 3$ and $N_{\mathrm{arch}} = 4$, the exact same three dominant measurement-assisted weight-5 bridge families (`X3+MZ6`, `X9+MZ2`, `X9+MZ6`, each $+2.0 \cdot u_2$) shift forward by one round (`(1,0)/(1,1) → (2,1)/(2,2)`) to rescue the newly opened blind round, while the smaller data-data Seesaw terms (`36` configs at $N_{\mathrm{arch}}=3$ vs. `30` at $N_{\mathrm{arch}}=4$) net to $-2.0 \cdot u_2$ in both cases!

---

## H. Ring-2 Mirror-Break Certificate for `Pen_coll (q4, q5)` on `Pen_d4_mid`

Rooted Tanner-graph / Weisfeiler–Lehman (WL) neighborhood certificate comparing `q4` and `q5` on `Pen_d4_mid`:

- **Ring 1 (100% Identical):**
  - `q4`: `Z-faces = {Z3(w=4, 1 Z-bnd), Z5(w=4, 0 Z-bnd)}`, `X-checks = {X1(w=4), X3(w=3)}` $\Rightarrow (\deg_Z, \deg_X, w_Z, w_X) = (2, 2, (4,4), (3,4))$.
  - `q5`: `Z-faces = {Z5(w=4, 0 Z-bnd), Z6(w=4, 1 Z-bnd)}`, `X-checks = {X1(w=4), X5(w=3)}` $\Rightarrow (\deg_Z, \deg_X, w_Z, w_X) = (2, 2, (4,4), (3,4))$.
- **Ring 2 / WL Step 1 (Exact Mirror Break between exit faces `Z3` and `Z6`):**
  - On `q4`'s exit face `Z3 = {q3, q4, q7, q10}`, the boundary corner `{q3, q7}` meets **`X2` (a 5-valent Penrose star vertex, weight 5)**, giving `q3` X-weights `(4, 5)` and exit boundary edge `q7` X-weights **`(3, 5)`**.
  - On `q5`'s exit face `Z6 = {q5, q6, q14, q18}`, the mirror corner `{q6, q18}` meets **`X7` (a 4-valent vertex, weight 4)**, giving `q6` X-weights `(4, 4)` and exit boundary edge `q18` X-weights **`(3, 4)`**.
  - Thus `q4` and `q5` share identical Ring-1 local classification (`Bulk + MidYard`, identical `Z` and `X` check weights) and diverge cleanly at **Ring 2 (WL step 1)** via the aperiodic 5-valent (`X2`) vs. 4-valent (`X7`) vertex asymmetry on their `Z3` vs. `Z6` exit faces.
