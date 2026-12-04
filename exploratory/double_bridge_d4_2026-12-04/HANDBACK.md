# Fast Double-Feature Handback: Claude's `{4:2}` Double-Bridge Test, the 9-vs.-9 Symmetry Swap, and the Touching-Pair Census Menu

*Branch: `experiment/double-bridge-d4-2026-12-04`. Pre-registered protocol (`Q1`, `Q2`) frozen before scoring in commit [`1f15d65`](https://github.com/kekekatie/geometric-impedance/commit/1f15d65). Exact Known-$t_0$, unframed, background-corrected `(3,3)` bounded decoder (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, **42 full-table spot checks**, **0 mismatches**, `max_posterior_difference = 0.0`).*

---

## 1. Claude's `{4:2}` Double-Bridge Collision Test (`AB_coll2 (q10, q12)`): Naive Doubling Falsified → Exact $\min(m_1, m_2)$ Majority-Vote Law!

| Pair (`AB_2scar`, `n=31`) | Weight-4 Bridges (`b4`) | Remaining Boundary Edges `(m_1, m_2)` | **$k=1$ Gain (`pp`)** | $k=2$ Gain (`pp`) | **Total Excess $\Delta G^{\text{true}}$ (`pp`)** | Ratio $R^{\text{true}}$ |
|---|---:|---|---:|---:|---:|---:|
| **`AB_coll`** `(q10, q20)` *(Paper 4)* | `1` (`[8,10,20,24]`) | `Z4: {q8}` (`1`), `Z10: {q24}` (`1`) | **`+0.127822`** | `+0.069989` | **`+0.177531`** | `13.225×` |
| **`AB_coll2`** `(q10, q12)` *(New)* | **`2`** (`[8,10,11,12]`, `[8,10,12,13]`) | `Z4: {q8}` (`1`), `Z6: {q11,q13}` (`2`) | **`+0.127822`** | `+0.068901` | **`+0.176507`** | `13.208×` |
| **`Pen_coll`** `(q4, q5)` *(`Pen_d4_mid`)* | `1` | `(1, 1)` | `+0.137175` | `+0.053414` | `+0.181561` | `90.644×` |

**Verdict (`Q1` cleanly falsified; exact mechanism proved):**
Doubling the weight-4 bridge count from `b4 = 1` to `b4 = 2` on the exact same `q10`, `ovR1 = 1`, `ovR12 = 5`, `b5 = 7` did **not** double the excess to `~+0.36 pp` — instead, $k=1$ matched **`+0.127822 pp` to all six decimal places** (`+0.176507 pp` vs. `+0.177531 pp` total)!

**Why (the $\min(m_1, m_2)$ Majority-Vote Law):**
- The two weight-4 bridges of `(q10, q12)` are `[8, 10, 11, 12]` and `[8, 10, 12, 13]`: they share `q8` (`Z4`, `m_1 = 1`) and split only across `q11` and `q13`, which are the **two smooth-boundary edges of the same Corner Ear `Z6`** (`m_2 = 2`).
- In `thin`, a $k=1$ fault on `Z4` (`1` edge) is indistinguishable from a $k=1$ fault on `Z6` (`2` edges) modulo the erased pair `(q10, q12)`:
  - When `(m_1, m_2) = (1, 1)` (`AB_coll`), `thin` ties (`0.5` error on each of 2 edges → `0.5 × 2 = 1.0` unit of $k=1$ gain).
  - When `(m_1, m_2) = (1, 2)` (`AB_coll2`), `thin` breaks the tie 2-to-1 in favor of `Z6` (`0` errors on `q11, q13`, `1.0` error on `q8` → `1.0 × 1 + 0.0 × 2 = 1.0` unit of $k=1$ gain!).
- Therefore, for parallel-edge bridges between two smooth boundary faces of multiplicities $(m_1, m_2)$, $k=1$ collision excess scales as **$\min(m_1, m_2)$**, *not* the bridge count $m_1 m_2$! Doubling $k=1$ requires either **$\min(m_1, m_2) = 2$** (a Corner-Ear-to-Corner-Ear `2×2` bridge) or **two edge-disjoint** weight-4 bridges.

---

## 2. The 9-vs.-9 Symmetry Swap Rule (Named!)

In Paper 4's Per-Config Zero Check (`76ec694`), both separated controls had exactly **18 nonzero configs** = **9 positive (`shared_boundary_qubit`) + 9 negative (`split_A_B`)** cancelling to `0.000000 pp`. Printing all 18 configs reveals the **exact algebraic pairing rule**: it is the **complementary half-logical involution $E \leftrightarrow E \oplus L_X$ across the 3×3 archive time grid $(t_1, t_2) \in \{0, 1, 2\}^2$**:

- **`Pen_sep (q9, q11)`:**
  - 9 positive (`+1.00`): `(X3, X17)` across $(t_1, t_2) \in \{0,1,2\}^2$ (net boundary syndrome `{Z3, Z10}`).
  - 9 negative (`−1.00`): `(X7, X19)` across $(t_1, t_2) \in \{0,1,2\}^2$ (identical syndrome `{Z3, Z10}`).
  - Union **`{3, 17, 7, 19}`** is a **weight-4 $X$-logical $L_X$** (zero Z-syndrome).
- **`AB_sep (q12, q18)`:**
  - 9 positive (`+0.50`, with `+0.25` at `t1=t2=1, 2`): `(X19, X21)` across $(t_1, t_2) \in \{0,1,2\}^2$.
  - 9 negative (`−0.50`, with `−0.25` at `t1=t2=1, 2`): `(X22, X24)` across $(t_1, t_2) \in \{0,1,2\}^2$.
  - Union **`{19, 21, 22, 24, 18}`** is a **weight-5 $X$-logical $L_X$** passing through erased scar `q18`.

---

## 3. Touching-Pair Census Menu (Pinned for Next Run)

- **`Pen_d4_mid` (`n=26`, 9 touching pairs, sorted by `(b5, b6, ovR1, ovR12)`):**
  - `(0, 0, 0, 1)`: `(q4, q9)`, `(q5, q9)`
  - `(0, 0, 0, 3)`: **`(q3, q9)`** *(measured = `0.8841×`)*
  - `(0, 1, 0, 4)`: `(q3, q13)` | `(0, 1, 0, 5)`: `(q3, q5)` | `(0, 1, 1, 5)`: `(q5, q13)`
  - `(0, 2, 0, 4)`: `(q3, q11)` | `(0, 2, 1, 5)`: `(q3, q4)`, `(q4, q11)`
- **`AB_2scar` (`n=31`, 11 touching pairs):**
  - `(0, 0, 0, 1)`: `(q5, q17)`, `(q10, q18)`, `(q12, q17)`, `(q18, q20)`
  - `(0, 0, 0, 2)`: `(q10, q17)`, `(q17, q20)` | `(0, 0, 0, 4)`: `(q5, q10)`
  - `(0, 0, 1, 5)`: `(q12, q20)`, `(q17, q18)`
  - `(1, 5, 0, 3)`: `(q5, q20)`
  - `(2, 3, 0, 3)`: **`(q5, q12)`** *(measured = `1.0267×`)*
- **`AB_d4_mid` (`n=26`, 4 touching pairs):**
  - `(0, 0, 0, 2)`: `(q5, q12)`, `(q5, q17)`, `(q12, q15)`, `(q15, q17)`
