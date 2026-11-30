# Two Kinds of Zero and a Shared-Clock Beacon: Defect Species Selectivity in Distance-4 Aperiodic Surface Codes

**K. T. Niedzwiecki**  
*Independent Researcher, South Australia*  
`niedzkatie@gmail.com`

---

## Abstract

*B can have nothing to say about A’s answer once the time is known, yet still help decide A’s answer by telling us what time it was.*

In distance-4 aperiodic surface-code patches (Ammann–Beenker and Penrose tilings), two simultaneously lost data qubits can couple even when their Ring-2 Z-face lightcones do not overlap and the onset time $t_0 \in \{1, 2\}$ is known (`1.090×` on `Pen_sep`, `1.266×` on `AB_sep`). Here we first calibrate the two-scar decoder by dissecting that separated-control residual, and then test **mixed defect species**—comparing same-species bit-flip scars ($X_A + X_B$) against opposite-species bit-flip/phase-flip scars ($X_A + Z_B$) on the exact same `d=(4,4)` patches (`Pen_d4_mid`, $n=26$; `AB_2scar`, $n=31$; untouched `(3,3)` bounded decoder, $p = 0.001$, exhaustive $k \le 2$, **0 full-table mismatches** across all checks).

Four findings establish clean species and timing rules on this substrate:
1. **Calibrating the Separated-Control Ghost & Two Kinds of Zero:** Removing the global committed-logical MAP frame (`frame = None`) and subtracting the zero-erasure background archive gain $G(\varnothing)$ collapses both separated controls to an exact net **`1.0000×`** (`+0.000000 pp` on `Pen_sep`, `−0.000000 pp` on `AB_sep`), isolating the prior residual as a global committed-frame effect. A per-configuration check folding $g_\varnothing(\text{cid})$ into every matched history reveals that this `0.000000 pp` aggregate zero is an exact **9-vs.-9 symmetric cancellation** in both tilings (9 positive `shared_boundary_qubit` configs cancelling 9 negative `split_A_B` configs, with >99.97% of configs identically zero)—distinct from an algebraic zero.
2. **Exact Algebraic Species Decoupling at Known Time (`S1`, 4-for-4):** Under known $t_0$, opposite-species pairs ($X_A + Z_B$) yield an exact algebraic zero (`1.0000×`, `+0.000000 pp`) across all four pairs, even on Same-Route Collisions where same-species pairs produce roughly **`+0.18 pp`** of excess gain.
3. **Second-Sector Timing Beacon at Unknown Time (`S2`, 4-for-4):** Hiding $t_0 \in \{1, 2\}$ breaks that cancellation: B's $Z$-sector checks weight round 1 versus round 2 differently, producing a positive cross-species gain on all four pairs (`+0.90%` to `+5.36%`, `+0.000043` to `+0.000320 pp`). Separating `thin` and `thick` proves **100%** of this cross-species gain comes from `thick` reading B's archived timing beacon (with literally **0** flips in `thin`), illustrated by concrete witness histories (`cid=934`, `cid=491` on `AB_touch`) where B's `1,000:1` onset likelihood ratio flips A's `logical_Z` verdict from wrong to right.
4. **Calibrated Same-Species Hierarchy & Cross-Tiling Collision Universality (`S3`, Partially Supported):** Under the **known-onset, unframed, background-corrected** interaction metric, both Same-Route Collisions produce nearly identical absolute excess gain (**`+0.18156 pp`** on Penrose, `90.64×`, vs. **`+0.17753 pp`** on AB, `13.22×`—within **2.3%** of each other). Contrary to our pre-registered `Separated ≤ Pen_touch` order, `Pen_touch` (`0.8841×`, `−0.001098 pp`, 0 bridges) crosses *below* Separated (`1.0000×`), revealing unexpected sub-additive screening when Ring-2 lightcones overlap without a shared logical bridge, whereas `AB_touch` (`1.0267×`, `+0.000256 pp`, 2 weight-5 bridges) sits above `1.0000×`.

---

## 1. Introduction

In Paper 3 (*From One Ring to Two*, `[ZENODO_DOI_PAPER3]`), stepping aperiodic surface codes from $d=(3,3)$ to $d=(4,4)$ established a 2-ring Z-face memory lightcone and tested two simultaneous erasures across Separated, Lightcone-Touching, and Same-Route Collision regimes. Revealing the true onset time $t_0 \in \{1, 2\}$ peeled off a uniform shared-clock slice, yet both spatially separated controls (`ovR12 = 0`, zero shared bridges $\le 6$) retained a positive residual (`1.090×` on `Pen_sep`, `1.266×` on `AB_sep`).

Before mapping how different defect species interact, we must calibrate that background floor. This paper executes a two-step investigation:
1. **Ghost Dissection (Section 3):** Isolate the source of the `1.090× / 1.266×` separated-control residual by testing the global committed-logical MAP frame (`frames[0]`), zero-erasure background subtraction $G(\varnothing)$, and a per-configuration cancellation check.
2. **Mixed Defect Species & Timing-Beacon Replay (Sections 4–5):** Place an $X$-sector scar ($X_A$) and a $Z$-sector scar ($Z_B$) on the exact same touching and collision pairs as same-species pairs ($X_A + X_B$), testing spatial selectivity at known $t_0$, clock-mediated cross-sector coupling at unknown $t_0$, and concrete history-level timing-beacon witnesses.

---

## 2. Calibrated Interaction Metric and Pre-Registration

All runs reuse the untouched `(3,3)` bounded decoder (`nd_infer.py`), `CorrectedPatchCode`, 128-bit safe `Indexed` / `Indexed2` prefilters, `p = 0.001`, and exhaustive $k \le 2$ ordinary faults on `Pen_d4_mid` (`n=26`, `12X/13Z`) and `AB_2scar` (`n=31`, `15X/15Z`).

Because a `d=(4,4)` patch carries a nonzero zero-erasure background archive gain $G(\varnothing)$ when unframed (`frame = None`), raw contrasts $G(A,B) - [G(A)+G(B)]$ double-count $G(\varnothing)$. We therefore define the **known-onset, unframed, background-corrected interaction**:
$$\Delta G^{\text{true}}(A, B) = \bigl[G(A, B) - G(\varnothing)\bigr] - \Bigl(\bigl[G(A) - G(\varnothing)\bigr] + \bigl[G(B) - G(\varnothing)\bigr]\Bigr), \qquad R^{\text{true}}(A, B) = \frac{G(A, B) - G(\varnothing)}{[G(A) - G(\varnothing)] + [G(B) - G(\varnothing)]}.$$
For opposite-species pairs ($X_A + Z_B$) scoring `logical_Z`, $Z_B$ alone satisfies $G(Z_B) = G(\varnothing)$, so cross-species coupling reduces to $\Delta G_{\text{cross}}(X_A, Z_B) = G(X_A, Z_B) - G(X_A)$ and $R_{\text{cross}} = [G(X_A, Z_B) - G(\varnothing)] / [G(X_A) - G(\varnothing)]$.

All protocols were frozen on dedicated branches prior to scoring:
- Separated-Control Ghost (`G1–G3`): `bc6a24a` → results `15121ec` (`experiment/separated-ghost-d4-2026-11-30`).
- Mixed Defect Species (`S1–S3`): `7eaad8b` → results `090c32b`, Astra micro-checks `76ec694` (`experiment/mixed-species-d4-2026-11-30`).

---

## 3. Dissecting the Separated-Control Ghost: Global Frame vs. Exact `1.0000×` Floor

### 3.1 Framed vs. Unframed Calibration

| Pair (`ovR12 = 0`, Known $t_0$) | Mode | Zero-Erasure $G(\varnothing)$ (`pp`) | Raw $R_{AB}$ | Net $G_A^{\text{net}} + G_B^{\text{net}}$ (`pp`) | Net $G_{AB}^{\text{net}}$ (`pp`) | **True $\Delta G^{\text{true}}$ (`pp`)** | **True $R^{\text{true}}$** |
|---|---|---:|---:|---:|---:|---:|---:|
| **`Pen_sep`** `(q9, q11)` | `framed` (`frames[0]`) | `+0.000069` | `1.0897×` | `0.007037` | `0.007750` | `+0.000712` | `1.1012×` |
| **`Pen_sep`** `(q9, q11)` | **`unframed` (`None`)** | `+0.007003` | `0.6440×` | `0.005664` | **`0.005664`** | **`+0.000000`** | **`1.0000×`** |
| **`AB_sep`** `(q12, q18)` | `framed` (`frames[0]`) | `+0.000000` | `1.2658×` | `0.004814` | `0.006094` | `+0.001279` | `1.2658×` |
| **`AB_sep`** `(q12, q18)` | **`unframed` (`None`)** | `+0.005758` | `0.6797×` | `0.006461` | **`0.006461`** | **`−0.000000`** | **`1.0000×`** |

Removing the global committed-logical MAP frame (`frames[0]`) and subtracting $G(\varnothing)$ collapses both separated controls to an exact net **`1.0000×`** (`0.000000 pp`) across both tilings (Figure 1a), confirming Suspect **G1**: the `1.090× / 1.266×` residual was mediated by the global committed frame bit. (Both framed and unframed answers belong in the record: the committed frame is a deliberate component of the streaming decoder studied in Papers 0–3, while removing it isolates pure unframed Bayesian coupling.)

### 3.2 Per-Config Zero Check: An Exact `9-vs.-9` Symmetric Cancellation

Folding $g_\varnothing(\text{cid})$ into every matched configuration before grouping (`dg_corr(cid) = [g_AB(cid) + g_0(cid)] - [g_A(cid) + g_B(cid)]`) reveals how the aggregate zero is formed (Figure 1b):

| Pair | Total Configs | Exact-Zero Configs | Nonzero Configs | Positive (`shared_boundary_qubit`) | Negative (`split_A_B`) | **Net $\Delta G^{\text{true}}$** |
|---|---:|---:|---:|---:|---:|---:|
| **`Pen_sep`** `(q9, q11)` | 74,306 | 74,288 | **18** | **9 configs** (`+0.000618 pp`) | **9 configs** (`−0.000618 pp`) | **`+0.000000 pp`** |
| **`AB_sep`** `(q12, q18)` | 106,031 | 106,013 | **18** | **9 configs** (`+0.000256 pp`) | **9 configs** (`−0.000256 pp`) | **`+0.000000 pp`** |

In both tilings, >99.97% of configurations are identically zero, while the remaining **18** split into an exact **9-vs.-9 symmetric cancellation** between 9 positive `shared_boundary_qubit` configurations and 9 negative `split_A_B` configurations. This establishes a sharp distinction between two kinds of zero: this **net aggregate zero** on separated controls versus the **algebraic zero** of opposite species at known $t_0$.

![Figure 1: Separated-control ghost calibration and exact 9-vs.-9 symmetric cancellation.](figures/fig1_two_kinds_of_zero.png)

---

## 4. Mixed Defect Species: Algebraic Selectivity vs. Shared-Clock Coupling

| Pair (`n`) | Regime | **Known-Onset, Unframed, Background-Corrected Same-Species (`X_A + X_B`)**: $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | Unknown-$t_0$ Same-Species (`X_A + X_B`): $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Known-$t_0$ Opposite-Species (`X_A + Z_B`)** *(Algebraic Zero)* | **Unknown-$t_0$ Opposite-Species (`X_A + Z_B`)** *(Shared-Clock Beacon)* |
|---|---|---:|---:|---:|---:|
| **`Pen_sep`** `(q9,q11)` | Separated (`ovR12=0`, 0 bridges) | **`+0.000000 pp`** (`1.0000×`) | — | — | — |
| **`AB_sep`** `(q12,q18)` | Separated (`ovR12=0`, 0 bridges) | **`−0.000000 pp`** (`1.0000×`) | — | — | — |
| **`Pen_touch`** `(q3,q9)` (`26`) | Lightcone-Touch (`ovR12=3`, 0 bridges) | **`−0.001098 pp`** (`0.8841×`) | `−0.000747 pp` (`0.9145×`) | **`+0.000000 pp`** (`1.0000×`) | **`+0.000043 pp`** (`1.0090×`) |
| **`AB_touch`** `(q5,q12)` (`31`) | Lightcone-Touch (`ovR12=3`, 2× w5 bridges) | **`+0.000256 pp`** (`1.0267×`) | `+0.000312 pp` (`1.0359×`) | **`+0.000000 pp`** (`1.0000×`) | **`+0.000200 pp`** (`1.0451×`) |
| **`Pen_coll`** `(q4,q5)` (`26`) | Same-Route Collision ($d_X^{\text{er}} = 2$) | **`+0.181561 pp`** (`90.64×`) | `+0.181003 pp` (`100.49×`) | **`+0.000000 pp`** (`1.0000×`) | **`+0.000051 pp`** (`1.0536×`) |
| **`AB_coll`** `(q10,q20)` (`31`) | Same-Route Collision ($d_X^{\text{er}} = 2$) | **`+0.177531 pp`** (`13.22×`) | `+0.176971 pp` (`13.99×`) | **`+0.000000 pp`** (`1.0000×`) | **`+0.000320 pp`** (`1.0355×`) |

1. **S1 Confirmed (Algebraic Zero at Known $t_0$):** When $t_0$ is known, B's $Z$-sector likelihood $r > 0$ multiplies both `logical_Z` hypotheses identically and cancels algebraically from $p_0 / (p_0 + p_1)$. All four opposite-species pairs yield `0.000000 pp` (`1.0000×`), verified by 560 full-table spot checks (`0` mismatches).
2. **S2 Confirmed (Second Sector Influences Verdict Through Shared Unknown Time):** When $t_0 \in \{1, 2\}$ is hidden, B's $Z$-sector likelihood weights round 1 and round 2 differently, shifting A's verdict positively on all four pairs (`+0.90%` to `+5.36%`, Figure 2b).
3. **S3 Partially Supported — Unexpected Sub-Additivity on `Pen_touch` & Cross-Tiling Collision Universality:**
   - **Flagged prediction miss:** Our frozen protocol predicted `Separated ≤ Pen_touch < AB_touch`. Instead, `Pen_touch` (`0.8841×`, `−0.001098 pp`) dropped *below* Separated (`1.0000×`), indicating unexpected sub-additive screening when Ring-2 lightcones overlap without a shared logical bridge. With one touching pair per tiling, the opposite signs (`−0.001098 pp` vs. `+0.000256 pp`) are measured cleanly, while quantifying the exact share attributable to `AB_touch`'s two weight-5 bridges remains open.
   - **Universal `~+0.18 pp` collision excess:** Both Same-Route Collisions produced **roughly `+0.18 pp` of excess archive gain** (`+0.18156 pp` on Penrose vs. `+0.17753 pp` on AB—within **2.3%** of each other!). Penrose's larger multiplier (`90.64×` vs. `13.22×`) stems from its ~7× smaller background-subtracted additive baseline (`~0.00203 pp` vs. `~0.01453 pp`), revealing cross-tiling universality behind the ratio gap (Figure 2a).

![Figure 2: Pure spatial same-species hierarchy and opposite-species algebraic zero vs. shared-clock beacon.](figures/fig2_species_force_matrix.png)

---

## 5. Timing-Beacon Replay: Pointing Directly at the Clock Clue

Splitting `thin` and `thick` separately under Unknown-$t_0$ unframed decoding (`X_A` alone vs. `X_A + Z_B`) resolves how B's clock clue acts (Figure 3a):

| Pair | `d_thick` (`pp`) | `d_thin` (`pp`) | `dG_cross` (`pp`) | `thick` Verdict Flips | `thin` Verdict Flips |
|---|---:|---:|---:|---|---|
| **`Pen_touch`** `(q3, q9)` | **`+0.000043`** (`100%`) | **`+0.000000`** (`0%`) | `+0.000043` | `0→1`: **40**, `1→0`: 35, `0.5→1`: 6, `0.5→0`: 6 | **None (`0`)** |
| **`AB_touch`** `(q5, q12)` | **`+0.000200`** (`100%`) | **`+0.000000`** (`0%`) | `+0.000200` | `0→1`: **49**, `1→0`: 24 | **None (`0`)** |

Because `thin` retains no archived rounds `(1, 2)` for B, B provides zero timing clue to `thin` (`0` flips in both tilings). **100%** of the cross-species gain comes from `thick` reading B's archived timing beacon.

Two concrete witness histories on `AB_touch` (`qA=5, qB=12`, Figure 3b) exhibit the mechanism directly:
- **Witness `cid=934`** (`faults = [X0@t1, X3@t1]`, true `onset = 2`, `vxA = 0, vzB = 1`, `truth = 0`): Before B, `r1/r2 = 1.0`, the decoder assigns `P(t0 = 2) = 0.0030`, and outputs **`label = 1`** (`p0 = 0.0040`, **wrong**). Adding B's $Z$-sector checks gives **`r_B(t0=1)/r_B(t0=2) = 0.0010`** (making round 2 **1,000× more plausible**), lifting `P(t0 = 2)` to **`0.7502`** and flipping A's verdict to **`label = 0`** (`p0 = 0.5010`, **right**).
- **Witness `cid=491`** (`faults = [X0@t0, X6@t1]`, true `onset = 1`, `vxA = 1, vzB = 1`, `truth = 1`): Before B, `P(t0 = 1) = 0.7490` gives **`label = 0`** (`p1 = 0.4990`, **wrong**). Adding B gives **`r_B(t0=1)/r_B(t0=2) = 998.0`** (~1,000:1 for round 1), lifting `P(t0 = 1)` to **`0.9997`** and flipping A's verdict to **`label = 1`** (`p1 = 0.6653`, **right**).

![Figure 3: Timing-beacon arm split (100% thick, 0 thin flips) and concrete witness replays on AB_touch.](figures/fig3_timing_beacon_witness.png)

---

## 6. Discussion and Scope

Calibrating the microscope first paid off twice: it separated the global committed-frame residual (`1.101× / 1.266×`) from an exact `1.0000×` unframed background-corrected zero floor (itself a 9-vs.-9 symmetric cancellation), and it revealed both the `~+0.18 pp` cross-tiling collision universality and the unexpected `0.8841×` screening regime on `Pen_touch`. Meanwhile, the mixed-species experiment pins down the exact channel by which opposite sectors communicate: algebraically decoupled once the round is known, yet positively coupled through `thick` when the shared onset round is hidden.

Two natural next directions follow: (1) sampling additional touching pairs across both tilings to separate Ring-2 screening from weight-5 bridge amplification, and (2) introducing staggered onset times ($t_{0,A} \ne t_{0,B}$) to test dynamic propagation once the shared clock is broken.

---

## Acknowledgements

The author thanks **GPT-6.2 Astra** for the bounded $(3,3)$ decoder framework, the mathematical audit distinguishing algebraic from aggregate zeros, and designing both the Per-Config Zero Check and the Timing-Beacon Replay; **Gemini / Antigravity** for implementing the calibrated `unframed` / `NoErasureSector` species decoders, executing the sweeps and micro-checks (`0` mismatches), and generating the figures and manuscript draft; and **Claude** for the earlier aperiodic tiling generator and pilot infrastructure. All scientific direction and responsibility rest solely with the author.

---

## References

1. K. T. Niedzwiecki, *How Much of the Past Does a Surface Code Need?*, Zenodo (2026), `10.5281/zenodo.24358202`.
2. K. T. Niedzwiecki, *Which Past Readings Matter? Local Boundary Topology in Aperiodic Surface Codes*, Zenodo (2026), `10.5281/zenodo.24492346`.
3. K. T. Niedzwiecki, *From Backup to Synergy: Dynamic Scar Accretion and $k=2$ Straddling Faults in Aperiodic Surface Codes*, Zenodo (2026), `[ZENODO_DOI_PAPER2]`.
4. K. T. Niedzwiecki, *From One Ring to Two: Memory Lightcones, Two-Scar Interactions, and Shared-Clock Coupling in Distance-4 Aperiodic Surface Codes*, Zenodo (2026), `[ZENODO_DOI_PAPER3]`.
