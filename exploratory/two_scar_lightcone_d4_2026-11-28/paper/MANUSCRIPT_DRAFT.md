# From One Ring to Two: Memory Lightcones, Two-Scar Interactions, and Shared-Clock Coupling in Distance-4 Aperiodic Surface Codes

**K. T. Niedzwiecki**  
*Independent Researcher, South Australia*  
`niedzkatie@gmail.com`

---

## Abstract

In distance-3 aperiodic surface-code patches (Ammann–Beenker and Penrose tilings), archival stabilizer readings around a single lost data qubit obey a tight local law: the immediate 4-check Ring-1 star recovers 97.3–99.7% of full-archive decoding gain, Corner-Ear boundaries create 16–27× single-face omission bottlenecks, and adjacent Z-faces act as strongly redundant backups ($I \approx +56\%$ to $+64\%$). Here we step the exact bounded $(3,3)$ decoder (`nd_infer.py` untouched, extended via a 128-bit safe prefilter and simultaneous two-site erasure marginal, $p = 0.001$, exhaustive $k \le 2$ ordinary faults) from $d=(3,3)$ to $d=(4,4)$ across **42.87 million** total site-histories with **0 full-table mismatches** across 25,772 spot checks.

Three pre-registered results emerge across both tilings:
1. **Single-Scar Lightcone Step-Out & End of the $k=1$ Bottleneck (2.47M histories):** Stepping from $d=3$ to $d=4$ eliminates the $k=1$ single-fault channel (`0.00000000 pp`). The 16–27× Corner-Ear bottleneck vanishes (`1.01×–1.21×`), Ring-1 recovery drops to 55.0–68.1%, and adding only the 3–5 edge-adjacent Ring-2 Z-faces restores **96.73–100.00%** (while Ring-2 X-checks add `0.00%`). Exact per-history forensics show that Penrose's Corner Ear reaches $I = -14.58\%$ synergy via a 6.7× Corner-Ear-only-misleads asymmetry, whereas Ammann–Beenker's Corner Ear cancels to $I = -0.32\%$ between nearly equal gross synergy (`-39.39%`) and redundancy (`+39.07%`).
2. **Two-Scar Three-Regime Interaction (24.53M histories):** Hosting all three regimes on one `d=(4,4)` patch per tiling (`Pen_d4_mid`, $n=26$; `AB_2scar`, $n=31$), **Same-Route Collisions** ($d_X^{\text{er}}: 4 \to 2$) re-ignite the $k=1$ channel, causing a **13.08×** (Penrose) / **11.68×** (AB) super-additive explosion and snapping Ring-1 union recovery straight back to **98.12% / 98.15%**. **Lightcone-Touching** pairs (`ovR12 = 3`, $d_X^{\text{er}} = 3$) raise Ring-1 union recovery to **71.79% / 75.05%** and show a `+59.0%` (`1.590×`) pure $k=2$ boost on `AB_touch` (which hosts 2 shared weight-5 $X$-logical bridges) versus `+4.7%` (`1.047×`) on `Pen_touch` (0 shared bridges $\le 6$). Unexpectedly, **Separated Controls** (`ovR12 = 0`, 0 shared bridges $\le 6$) still show `+13.6%` (`1.136×`) and `+35.4%` (`1.354×`) pure $k=2$ super-additivity.
3. **Known-Onset ($t_0$) Timing-vs.-Space Ablation (15.87M histories):** Revealing the true onset time $t_0 \in \{1, 2\}$ peels off a nearly identical **universal shared-clock floor of `0.000258–0.000289 pp`** across all four pure-$k=2$ pairs in both tilings. On `Pen_touch` (0 bridges), 77.1% of the excess vanishes (`1.047× → 1.010×`). On `AB_touch` (2 weight-5 bridges), **92.7% of the excess survives** (`1.590× → 1.507×`), cleanly isolating the spatial bridge coupling. On `Pen_sep` and `AB_sep`, a genuine non-timing residual (`1.090×`, `1.266×`) persists through the global `thin` logical-parity / committed-frame inference.

---

## 1. Introduction and Lineage

When a planar surface code loses a data qubit at an unknown past round $t_0$, how much of the stabilizer archive must be retained to decode the logical observable accurately? Earlier work in this four-paper sequence established that on distance-3 planar patches—both square lattices [1] and aperiodic Ammann–Beenker (AB) and Penrose tilings [2, 3]—archival value is governed by local boundary topology rather than global tiling symmetry:
- **Paper 0** (*How Much of the Past...*, `10.5281/zenodo.24358202`) introduced the bounded $(3,3)$ committed-frame decoder and showed that the 4-check local star ("Narrow Now") captures nearly all archival benefit at $d=3$.
- **Paper 1** (*Which Past Readings Matter?*, `10.5281/zenodo.24492346`) proved via a 2×2 role reversal on AB and Penrose $d=(3,3)$ patches that Corner-Ear boundary faces create 16–27× omission-cost bottlenecks, while paired adjacent faces act as strongly redundant backups ($I \approx +56\%$ to $+64\%$).
- **Paper 2** (*From Backup to Synergy*, `[ZENODO_DOI_PAPER2]`) grew aperiodic patches dynamically around a live scar, uncovering a three-phase life cycle (Exposed Ear → Healed/Persistent → Buried/Dissipated) and proving that burying a scar off-route flips $I$ from positive redundancy to negative synergy ($-4.5\%$ to $-8.8\%$) purely through $k=2$ straddling faults.

Every result in Papers 0–2 lived at $d=(3,3)$, where single ordinary faults ($k=1$) dominate on-route decoding and a single lost edge drops remaining code distance to $d^{\text{er}}=2$. Stepping to **$d=(4,4)$** changes the physics qualitatively:
1. A single lost edge leaves $d^{\text{er}}=3$, suppressing the $k=1$ single-fault channel completely and placing even *on-route* scars into the pure $k=2$ regime.
2. Two simultaneous lost edges remain decodable even when they collide on the same shortest weight-4 logical ($d^{\text{er}} = 4 - 2 = 2$), making $d=(4,4)$ the lowest distance where all three two-scar regimes—**Separated**, **Lightcone-Touching**, and **Same-Route Collision**—can be tested cleanly on the same patch.

---

## 2. Methods and Exact Decoder Extensions

All experiments reuse the untouched `nd_infer.py` bounded $(w_{\text{frame}}=3, w_{\text{dec}}=3)$ decoder, `CorrectedPatchCode`, `p = 0.001` (`ODDS = p/(1-p)`), shared-onset inference over $t_0 \in \{1, 2\}$, and exhaustive $k \in \{0, 1, 2\}$ ordinary-fault ensembles (`pool` of all $X, Z$ data faults and $M_X, M_Z$ measurement faults across $T=5$ rounds).

### 2.1 128-Bit Safe Prefilter (`Indexed`)
In `nd_infer.py`, detector signatures are packed into a single `np.uint64`, which overflows once a sector exceeds 12 checks ($5 \times 13 = 65 > 64$ bits). Because $d=(4,4)$ patches have $12\text{–}15$ checks per sector ($60\text{–}75$ detectors), our experiment-local `Indexed` subclass splits detector packing cleanly into `SIGP_LO` (bits `0..63`) and `SIGP_HI` (bits `64..127`) while leaving `nd_infer.py` completely unmodified.

### 2.2 Simultaneous Two-Site Erasure (`Indexed2`) and Known-$t_0$ Ablation
For two simultaneous erasures $(e_A, e_B)$ sharing onset $t_0 \in \{1, 2\}$, `Indexed2` replaces the single-erasure sum over $e \in \{0, 1\}$ (weight $1/2$ each) with the exact 4-state joint free-Pauli marginal over $(e_A, e_B) \in \{(0,0), (1,0), (0,1), (1,1)\}$ (weight $1/4$ each) with XOR detector/boundary/logical shifts $0, s_A, s_B, s_A \oplus s_B$. Each ordinary-fault configuration is simulated across all **32 simultaneous erasure variants** $(t_0, v_{X,A}, v_{Z,A}, v_{X,B}, v_{Z,B}) \in \{1, 2\} \times \{0, 1\}^4$.

For the **Known-$t_0$ Ablation**, the true onset $t_0$ is revealed to both `thin` and archived arms; because $t_0$ is fixed, the $Z$-sector marginal $r > 0$ cancels identically from $p_0 / (p_0 + p_1)$, and every full-table spot check explicitly recomputes $r$ to verify exact equivalence. Across all three experimental phases (**42,869,400** total histories), **25,772** independent full-table spot checks recorded **0 mismatches** (`max_posterior_difference <= 2.22e-16`).

### 2.3 Pre-Registration Discipline
Every experiment was frozen in a committed `PROTOCOL.md` before any decoder scoring:
- Single-scar `d=(4,4)` scale ladder (`H1–H3`): commit `5665179` → results `ad5a876`, Ring-2 & forensics `fcefbfb` (branch `experiment/scale-ladder-d4-2026-11-27`).
- Two-scar lightcone interaction (`H1–H3`): commit `cd555f5` → results `5b4384b` (branch `experiment/two-scar-lightcone-d4-2026-11-28`).
- Known-$t_0$ timing-vs.-space ablation (`T1–T2`): commit `7a7ad60` → results `16832d2` (branch `experiment/two-scar-lightcone-d4-2026-11-28`).

---

## 3. Single-Scar `d=(3,3) → d=(4,4)` Scale Ladder and the 2-Ring Lightcone Law

We constructed a matched 2×2 matrix of 13-tile `d=(4,4)` patches ($n = 26\text{–}28$, 13 Z-faces each) pairing a Bulk face (`bndS=0`) with either a Middle Yard (`bndS=1`) or a Corner Ear (`bndS=2`) across both tilings.

### 3.1 Narrow-Now Loosening and Falsification of the `d=3` Corner-Ear Bottleneck

| Site (`d=(4,4)`) | Local Scar Pair | $n$ | Histories | Full Gain (`pp`) | Ring 1 (`intact`) | Bulk `%` | Boundary `%` | Face Ratio | Paired $I$ *(100% $k=2$)* |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`AB_d4_mid`** | Bulk(0,4) + MidYard(1,3) | 26 | 594,448 | `+0.004282` | **68.14%** | 37.47% | 30.86% | `1.22×` | `+0.2%` |
| **`AB_d4_ear`** | Bulk(0,4) + CornerEar(2,2) | 28 | 690,568 | `+0.005230` | **57.10%** | 25.84% | 31.26% | `1.21×` | `−0.3%` |
| **`Pen_d4_mid`** | Bulk(0,4) + MidYard(1,3) | 26 | 594,448 | `+0.004197` | **55.01%** | 29.65% | 29.45% | `1.01×` | `+3.9%` |
| **`Pen_d4_ear`** | Bulk(0,4) + CornerEar(2,2) | 26 | 594,448 | `+0.002884` | **66.96%** | 26.19% | 26.49% | `1.01×` | **`−14.6%`** |

- **H1 Confirmed 4-for-4:** Ring-1 ("Narrow Now") recovery drops from **97.3–99.7%** at $d=3$ to **55.0–68.1%** at $d=4$ across all four sites: 32–45% of archival value now lives beyond Ring 1.
- **H2 Cleanly Falsified:** The 16–27× Corner-Ear omission bottleneck from Paper 1 vanishes completely at $d=4$ (`1.21×` on `AB_d4_ear`, `1.01×` on `Pen_d4_ear`). At $d=4$, $k=1$ contributes literally `0.00000000 pp`, proving that the 16–27× Corner-Ear bottleneck was strictly a $d=3$ / $k=1$ single-fault phenomenon.
- **H3 Regime Shift:** With $k=1$ absent, $I$ drops from `+56%–64%` ($d=3$) into the pure $k=2$ regime (`−14.6%` to `+3.9%`), with both MidYard pairs mildly positive (`+0.2%`, `+3.9%`) and both CornerEar pairs negative (`−0.3%`, `−14.6%`).

### 3.2 Radial Ring-2 Closure: One Clean Ring per Distance Step

| Site | Ring 1 (`D.star`, 4 checks) | **Ring 1 + Ring 2 Z** (checks) | Ring 1 + Ring 2 XZ | **Ring 1–3 Z** | All Z (15 checks) | Full Thick |
|---|---:|---:|---:|---:|---:|---:|
| **`AB_d4_mid`** | 68.14% | **`99.20%`** (9) | 99.20% | **`100.00%`** | 100.00% | 100.00% |
| **`AB_d4_ear`** | 57.10% | **`99.36%`** (8) | 99.36% | **`100.00%`** | 100.00% | 100.00% |
| **`Pen_d4_mid`** | 55.01% | **`96.73%`** (9) | 96.73% | **`100.00%`** | 100.00% | 100.00% |
| **`Pen_d4_ear`** | 66.96% | **`100.00%`** (7) | 100.00% | **`100.00%`** | 100.00% | 100.00% |

Adding only the **3–5 edge-adjacent Ring-2 Z-faces** jumps recovery straight from 55.0–68.1% to **96.73–100.00%** (Figure 1a), while adding Ring-2 X-checks contributes **`0.00%`** (`0.000000 pp`) on all four sites. Stepping code distance from $d=3$ to $d=4$ steps the memory lightcone outward by **exactly one pure Z-face ring**.

### 3.3 Exact $k=2$ Forensics: Why `Pen_d4_ear` Reaches `−14.6%` While `AB_d4_ear` Cancels to `−0.3%`

Exact per-history decomposition of $\Delta I = (c_{\text{bulk}} + c_{\text{bnd}}) - (c_{\text{both}} + c_{\text{neither}})$ across 1,285,016 histories (Figure 1b) reveals that **both** Corner Ears carry substantial $k=2$ synergy driven by the exact two modes identified in Paper 2:
- **`AB_d4_ear` (`I = −0.32%`):** Gross synergy (`−39.39%`) is nearly cancelled by gross redundancy (`+39.07%`), and its two one-sided-misleads channels are nearly symmetric (`[1,1,0,1]` Ear-only misleads: `−8.61%` vs. `[1,0,1,1]` Bulk-only misleads: `−7.66%`).
- **`Pen_d4_ear` (`I = −14.58%`):** Gross redundancy is half as large (`+19.64%`), while a **6.7× one-sided asymmetry** dominates synergy: keeping *only* the Corner Ear `Z10` without the Bulk face `Z8` (`[1,1,0,1]`, 67 histories, `−19.94%`) actively misleads the decoder relative to keeping neither face, reinforced by pure AND-gate straddling pairs (`[1,0,0,0]`, 36 histories, `−10.71%`).

![Figure 1: Single-scar d=3 to d=4 radial lightcone step-out and exact k=2 Corner-Ear forensic tug-of-war.](figures/fig1_d4_lightcone_and_forensics.png)

---

## 4. Two-Scar Lightcone Interactions Across Three Regimes

To eliminate patch-to-patch confounds, all three two-scar regimes—**Separated Control** (`ovR12 = 0`, $d_X^{\text{er}} = 3$), **Lightcone-Touching** (`ovR1 = 0, ovR12 = 3`, $d_X^{\text{er}} = 3$), and **Same-Route Collision** (`ovR1 = 1`, $d_X^{\text{er}} = 2$)—were hosted on a **single `d=(4,4)` patch per tiling**: `Pen_d4_mid` ($n=26$, `12X/13Z`) and `AB_2scar` ($n=31$, `15X/15Z`). We compare joint full-archive gain $G(A, B)$ against the additive sum $G(A) + G(B)$ of single-scar baselines on the same patch via $R_{AB} = G(A,B) / [G(A)+G(B)]$ and $\Delta G_{AB} = G(A,B) - [G(A)+G(B)]$.

| Pair | Tiling (`n`) | Regime (`ovR1`, `ovR12`, $d_X^{\text{er}}$) | $G(A)+G(B)$ (`pp`) | **$G(A, B)$ (`pp`)** | **Ratio $R_{AB}$** | $k$-Breakdown `[k0, k1, k2]` | Union **R1 → R2** | Shared Bridges ($\le 6$) |
|---|---|---|---:|---:|---:|---|---|---|
| **`Pen_sep`** `(q9,q11)` | Penrose (`26`) | Separated (`0, 0, 3`) | `0.006797` | **`0.007724`** | **`1.136×`** | `[0, 0, 0.007724]` | `64.75% → 99.33%` | `{}` |
| **`Pen_touch`** `(q3,q9)` | Penrose (`26`) | Lightcone-Touch (`0, 3, 3`) | `0.007938` | **`0.008314`** | **`1.047×`** | `[0, 0, 0.008314]` | **`71.79%`** `→ 98.55%` | `{}` |
| **`Pen_coll`** `(q4,q5)` | Penrose (`26`) | Same-Route (`1, 6, 2`) | `0.006505` | **`0.085114`** | **`13.084×`** | `[0, 0.060014, 0.025100]` | **`98.12%`** `→ 99.57%` | `{4:1, 5:2, 6:2}` |
| **`AB_sep`** `(q12,q18)` | AB (`31`) | Separated (`0, 0, 3`) | `0.004430` | **`0.005998`** | **`1.354×`** | `[0, 0, 0.005998]` | `60.43% → 94.43%` | `{}` |
| **`AB_touch`** `(q5,q12)` | AB (`31`) | Lightcone-Touch (`0, 3, 3`) | `0.006006` | **`0.009550`** | **`1.590×`** | `[0, 0, 0.009550]` | **`75.05%`** `→ 92.88%` | **`{5:2, 6:3}`** |
| **`AB_coll`** `(q10,q20)` | AB (`31`) | Same-Route (`1, 5, 2`) | `0.008653` | **`0.101036`** | **`11.677×`** | `[0, 0.063911, 0.037125]` | **`98.15%`** `→ 99.59%` | `{4:1, 5:7, 6:12}` |

Three clean physical behaviors govern the two-scar phase diagram (Figure 2):
1. **Same-Route Collisions Re-Ignite $k=1$ (H3 Confirmed 2-for-2):** Dropping $d_X^{\text{er}}$ from $4 \to 2$ re-opens the $k=1$ single-fault channel (`+0.0600 pp` / `+0.0639 pp`) and amplifies $k=2$ by `~4×`, producing a **13.08×** (`Pen_coll`) and **11.68×** (`AB_coll`) super-additive explosion. Simultaneously, Ring-1 union recovery snaps straight back to **98.12% / 98.15%**—virtually identical across both tilings—returning to $d=3$-like single-ring localization.
2. **Lightcone-Touching Raises Ring-1 Union Recovery and Exposes Weight-5 Bridges (H2 Confirmed):** In both tilings, Ring-1 union recovery jumps from 49–66% (single-scar) to **71.79%** (`Pen_touch`) and **75.05%** (`AB_touch`) because each scar's Ring-1 star samples the other scar's Ring-2 lightcone. Meanwhile, `AB_touch` jumps to **`1.590×` (`+59.0%`)** whereas `Pen_touch` sits at **`1.047×` (`+4.7%`)**—explained directly by shared logical bridges: `AB_touch` hosts **2 weight-5 $X$-logical bridges** passing through *both* scars (remaining weight $5 - 2 = 3$, opening a new $k=2$ channel), whereas `Pen_touch` has **0** shared bridges of weight $\le 6$.
3. **Separated Controls Are Not Strictly Additive (H1 Partially Falsified):** Even with `ovR12 = 0` and zero bridges of weight $\le 6$, `Pen_sep` (`1.136×`) and `AB_sep` (`1.354×`) still exhibit pure $k=2$ super-additivity, motivating the timing-vs.-space ablation in Section 5.

![Figure 2: Two-scar super-additivity and union Ring-1/Ring-2 lightcone closure across three regimes.](figures/fig2_two_scar_three_regimes.png)

---

## 5. Known-Onset ($t_0$) Ablation: Separating the Shared-Clock Floor from Spatial Bridges

To test whether simultaneous unknown onset $t_0 \in \{1, 2\}$ couples spatially disjoint scars at a distance, we replayed the four pure-$k=2$ pairs and their six single-scar baselines with $t_0$ revealed to both `thin` and archived arms (15,869,656 histories, 7,200 full-table + $Z$-sector spot checks, 0 mismatches).

| Pair (Bridges $\le 6$) | Unknown $t_0$: **$R_{AB}$** ($\Delta G$, `pp`) | Known $t_0$: $G(A)+G(B)$ | Known $t_0$: $G(A,B)$ | Known $t_0$: **$R_{AB}$** ($\Delta G$, `pp`) | Timing Slice Removed (`pp`, `%`) | Known-$t_0$ Union **R1 → R2** |
|---|---:|---:|---:|---:|---:|---|
| **`Pen_sep`** `(0)` | **`1.136×`** (`+0.000927`) | `0.007175` | `0.007818` | **`1.090×`** (`+0.000644`) | **`−0.000283` (`30.6%`)** | `66.63% → 99.34%` |
| **`Pen_touch`** `(0)` | **`1.047×`** (`+0.000375`) | `0.008273` | `0.008359` | **`1.010×`** (`+0.000086`) | **`−0.000289` (`77.1%`)** | `72.90% → 98.77%` |
| **`AB_sep`** `(0)` | **`1.354×`** (`+0.001567`) | `0.004814` | `0.006094` | **`1.266×`** (`+0.001279`) | **`−0.000288` (`18.4%`)** | `61.15% → 94.62%` |
| **`AB_touch`** `(2× w5)` | **`1.590×`** (`+0.003545`) | `0.006477` | `0.009764` | **`1.507×`** (`+0.003287`) | **`−0.000258` (`7.3%`)** | `76.09% → 93.12%` |

Revealing $t_0$ cleanly splits the two-scar excess into two components (Figure 3):
1. **A Universal Shared-Clock Floor (`~0.00026–0.00029 pp`):** Across all four pairs in both tilings, revealing $t_0$ removes an almost identical timing slice (`0.000258` to `0.000289 pp`). Shared unknown timing creates a tiling-independent coupling floor between simultaneous losses.
2. **Spatial Bridge Isolation (T2 Confirmed):** On `Pen_touch` (0 shared bridges $\le 6$), revealing $t_0$ removes **77.1%** of the excess and collapses $R_{AB}$ to **`1.010×`**. On `AB_touch` (2 shared weight-5 bridges), **92.7% of the excess survives** (`+0.003287 pp`, **`R_AB = 1.507×`**), directly isolating the spatial weight-5 bridge contribution.
3. **Non-Local Residual on Separated Controls (T1 Partially Confirmed):** Even after removing the `~0.00028–0.00029 pp` clock slice (`30.6%` on `Pen_sep`, `18.4%` on `AB_sep`), a genuine non-timing residual survives (`1.090×`, `1.266×`) despite `ovR12 = 0` and zero bridges $\le 6$.

![Figure 3: Known-t0 ablation separating the universal ~2.8e-4 pp shared-clock floor from spatial bridge and non-local residuals.](figures/fig3_known_t0_ablation.png)

---

## 6. Discussion and Scope

Stepping from $d=3$ to $d=4$ yields a coherent geometric picture of archival memory in aperiodic surface codes:
- **Distance sets the lightcone radius:** At $d=3$, archival memory sits inside Ring 1 (97.3–99.7%) and Corner-Ear boundaries produce 16–27× bottlenecks driven by $k=1$. At $d=4$, $k=1$ vanishes, the 16–27× bottleneck disappears, and the memory lightcone expands outward by **exactly one pure Z-face ring** (Ring 1 + Ring 2 Z recovers 96.73–100.00%).
- **Two scars couple through three distinct mechanisms:** (i) *Same-route collisions* drop $d_X^{\text{er}} \to 2$, re-igniting $k=1$ (`11.7×–13.1×`) and collapsing the lightcone back to Ring 1 (`98.1%`); (ii) *Shared weight-5 logical bridges* drive a strong pure-$k=2$ spatial boost (`1.507×` on `AB_touch` even with $t_0$ known); and (iii) *Simultaneous unknown onset* adds a universal `~0.00028 pp` shared-clock floor across both tilings.
- **Open scope:** Two clean questions remain for future work: (a) dissecting the surviving `1.090× / 1.266×` known-$t_0$ residual on `Pen_sep` / `AB_sep` (likely mediated by global `thin` committed-frame / logical-parity interference under dual erasures), and (b) testing whether the lightcone radius continues stepping outward at $d=(5,5)$ using a targeted $k=3$ sector decoder, since exhaustive $k \le 3$ enumeration becomes combinatorially intractable at $d=5$.

---

## 7. Data Availability and Reproducibility

All frozen protocols, patch JSONs, result JSONs, figure scripts, and standalone runners are archived in `https://github.com/kekekatie/geometric-impedance`:
- Branch `experiment/scale-ladder-d4-2026-11-27`: protocol `5665179`, results `ad5a876`, Ring-2 & forensics `fcefbfb` (`exploratory/scale_ladder_d4_2026-11-27/`).
- Branch `experiment/two-scar-lightcone-d4-2026-11-28`: protocol `cd555f5`, results `5b4384b`, Known-$t_0$ protocol `7a7ad60`, ablation results `16832d2` (`exploratory/two_scar_lightcone_d4_2026-11-28/`).

---

## Acknowledgements

The author thanks **GPT-6.2 Astra** for originating the bounded $(3,3)$ committed-frame decoder framework and designing the Known-$t_0$ timing-vs.-space ablation (`T1`, `T2`); **Gemini / Antigravity** for implementing the 128-bit `Indexed` and simultaneous two-site `Indexed2` decoders, executing and verifying the 42.87M-history sweeps, and generating the figures and manuscript draft; and **Claude** for the earlier $d=(3,3)$ aperiodic tiling generator and pilot infrastructure. All scientific direction, experimental decisions, and responsibility for the manuscript rest solely with the author.

---

## References

1. K. T. Niedzwiecki, *How Much of the Past Does a Surface Code Need?*, Zenodo (2026), `10.5281/zenodo.24358202`.
2. K. T. Niedzwiecki, *Which Past Readings Matter? Local Boundary Topology in Aperiodic Surface Codes*, Zenodo (2026), `10.5281/zenodo.24492346`.
3. K. T. Niedzwiecki, *From Backup to Synergy: Dynamic Scar Accretion and $k=2$ Straddling Faults in Aperiodic Surface Codes*, Zenodo (2026), `[ZENODO_DOI_PAPER2]`.
