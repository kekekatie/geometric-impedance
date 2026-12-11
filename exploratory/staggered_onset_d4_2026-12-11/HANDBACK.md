# Staggered Onset Times ($t_{0,A} \ne t_{0,B}$) on `d=(4,4)` Aperiodic Patches — Handback

*Branch: `experiment/staggered-onset-d4-2026-12-11`. Pre-registered protocol (`D1`, `D2`, `D3`) frozen before scoring in commit [`93a39aa`](https://github.com/kekekatie/geometric-impedance/commit/93a39aa). Exact Known-$(t_A, t_B)$, unframed, background-corrected same-species (`X_A + X_B`) `(3,3)` bounded decoder (`Indexed2Staggered`, `nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, **44 full-table spot checks**, **0 mismatches**, `max_posterior_difference = 0.0`).*

---

## Complete 16-Cell Ordered Timing Matrix (`(1,1), (2,2), (1,2), (2,1)`)

| Pair (`n`) | Simultaneous `(1,1)` $\Delta G^{\text{true}}$ (`pp`) | Simultaneous `(2,2)` $\Delta G^{\text{true}}$ (`pp`) | **Staggered `(1,2)`** $\Delta G^{\text{true}}$ (`pp`) | **Staggered `(2,1)`** $\Delta G^{\text{true}}$ (`pp`) | **Order Asym. $\Delta_{\text{order}}$** | **Stagger Shift $\Delta_{\text{stagger}}$** | $k=1$ Ratio (Stag / Sim) | Indep. Unknown Clocks $G_{AB}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Pen_coll`** `(q4,q5)` (`26`) | `+0.181458` | `+0.181664` | **`+0.273457`** | **`+0.273457`** | **`+0.000000`** | **`+0.091896`** (`+50.6%`) | **`1.500000×`** (`3/2`) | `0.212701 pp` |
| **`AB_coll2`** `(q10,q12)` (`31`) | `+0.176507` | `+0.176507` | **`+0.268759`** | **`+0.268759`** | **`+0.000000`** | **`+0.092252`** (`+52.3%`) | **`1.500000×`** (`3/2`) | `0.206831 pp` |
| **`AB_touch`** `(q5,q12)` (`31`) | `+0.000256` | `+0.000256` | **`+0.000512`** | **`+0.000512`** | **`+0.000000`** | **`+0.000256`** (**`2.000×`**) | *(pure $k=2$)* | `0.014514 pp` |
| **`Pen_touch`** `(q3,q9)` (`26`) | `−0.001098` | `−0.001098` | **`−0.001167`** | **`−0.001167`** | **`+0.000000`** | **`−0.000069`** (`+6.3%`) | *(pure $k=2$)* | `0.014658 pp` |

---

## Three Crisp Dynamical Laws (Verdicts on D1, D2, D3)

1. **The Exact `3/2` (`+50.0%`) Staggered-Collision Amplification Law (D1 & D2 Confirmed — Bigger Than Expected!):**
   - On **both** `Pen_coll` (`+0.137175 → +0.205762 pp`) and `AB_coll2` (`+0.127822 → +0.191733 pp`), staggering the two colliding scars across rounds `(1, 2)` or `(2, 1)` amplifies the $k=1$ archive gain by **literally `3/2 = 1.500000×`** — and boosts total excess by **`+0.0919 pp` (Penrose) / `+0.0923 pp` (AB)** (matching within **0.4%** across two different aperiodic tilings!).
   - **Exact physical mechanism:** When two colliding scars break in the *same* archived round $t_0 \in \{1, 2\}$, even the full archive (`thick`) has a 1-round blind spot where a $k=1$ fault on the left vs. right exit at round $t_0$ is identical modulo the two simultaneous erasures (`thick` rescues `2/3` of the archived rounds `t ∈ {0, 1, 2}`). Staggering them (`t_A ≠ t_B`) eliminates that same-round coincidence so `thick` rescues **`3/3` archived rounds** while `thin` (which only sees the cumulative boundary parity `bz = d0 ^ d1 ^ d2`) stays equally blind — yielding an exact **`3/2`** amplification!
2. **Staggering Strengthens Pure-$k=2$ Touching Interactions Too:**
   - On **`AB_touch` (`b5 = 2`)**, staggering **doubles** the bridge lift (`+0.000256 → +0.000512 pp`, exact `2.000×`!).
   - On **`Pen_touch` (`b5 = 0`)**, staggering slightly deepens Ring-2 screening (`−0.001098 → −0.001167 pp`, `+6.3%`).
3. **Exact Time-Reversal Symmetry Across All Four Pairs (D3 — Clean Null on Ordering Asymmetry):**
   - Across **all four pairs**—including all three asymmetric `Bulk+MidYard` vs. `Bulk+CornerEar` pairs (`AB_coll2`, `AB_touch`, `Pen_touch`)—**`Δ_order = ΔG(1, 2) − ΔG(2, 1) = +0.000000 pp` to six decimal places!**
   - **Why:** In the unframed `T=5` archive, swapping `(t_A=1, t_B=2) ↔ (t_A=2, t_B=1)` simply permutes archived rounds `1 ↔ 2` inside `bz = d0 ^ d1 ^ d2` (which is symmetric under any permutation of `{0, 1, 2}`) while leaving live rounds `(3, 4)` unchanged. Breaking time-reversal symmetry therefore requires a genuinely asymmetric temporal window (e.g., an asymmetric decay/measurement-error schedule or a live-round erasure at $t=3$).
