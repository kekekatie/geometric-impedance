# Closing the Static `d=(4,4)` Drawer: AB Weight-5 Bridge Forensics & Collision `(m1, m2)` Audit

*Branch: `experiment/touching-census-d4-2026-12-05`. Exact Known-$t_0$, unframed, background-corrected `(3,3)` bounded decoder (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, `106,031` matched configs with $g_\varnothing(\text{cid})$ folded in, **16 full-table spot checks**, **0 mismatches**, `max_posterior_difference = 0.0`).*

---

## 1. AB Weight-5 Bridge Wiring & Forensic Lineup: `(q5, q20)` vs. `(q5, q12)`

### Exact Bridge Supports on `AB_2scar` (`n = 31`)
Both pairs share the exact same **`q3` (`Z2`, S1) – `q5` (`Z2, Z3`) – `q9` (`Z3, Z5`, bulk)** trunk and split only at the smooth S2 exit:
- **`AB (q5, q20)` (`b5 = 1`, `b6 = 5`, `+0.001279 pp`):**
  - Weight-5 bridge (1): `(3, 5, 9, 20, 24)` — remaining 3 qubits: `q3` (`Z2`, S1), `q9` (`Z3, Z5`, bulk), **`q24` (`Z10`, S2, multiplicity `1`)**.
  - Weight-6 bridges (5): `(3,5,9,11,20,23)`, `(3,5,9,13,20,23)`, `(3,5,9,20,21,25)`, `(3,5,9,20,21,28)`, `(5,7,8,9,20,24)`.
- **`AB (q5, q12)` (`b5 = 2`, `b6 = 3`, `+0.000256 pp`):**
  - Weight-5 bridges (2): `(3, 5, 9, 11, 12)` and `(3, 5, 9, 12, 13)` — remaining 3 qubits: `q3` (`Z2`, S1), `q9` (`Z3, Z5`, bulk), **`{q11, q13}` (both smooth edges of Corner Ear `Z6`, S2, multiplicity `2`)**.
  - Weight-6 bridges (3): `(3,5,9,12,23,24)`, `(5,7,8,9,11,12)`, `(5,7,8,9,12,13)`.

### Exact Matched Per-Config Forensic Verdict: **Seesaw Cancellation Balance!**

| Pair | `(b5, b6)` | Nonzero Configs | Positive Configs (Gross `+pp`) | Negative Configs (Gross `−pp`) | **Net $\Delta G^{\text{true}}$ (`pp`)** | Ratio $R^{\text{true}}$ |
|---|---|---:|---:|---:|---:|---:|
| **`AB (q5, q20)`** | `(1, 5)` | `164` | **`91`** (`+0.004750`) | **`73`** (`−0.003471`) | **`+0.001279`** | **`1.1325×`** |
| **`AB (q5, q12)`** | `(2, 3)` | `175` | **`89`** (`+0.004590`) | **`86`** (`−0.004334`) | **`+0.000256`** | **`1.0267×`** |

**Plain-English Mechanism:**
The 5× flip (`+0.001279 pp` vs. `+0.000256 pp`) is **not** because `AB (5, 12)` generates less positive bridge lift — its gross positive side (**`+0.004590 pp`**, `89` configs) is within **3.4%** of `AB (5, 20)` (**`+0.004750 pp`**, `91` configs)! Instead, the entire 5× drop comes from **Seesaw cancellation on the negative side** (`−0.004334 pp`, `86` configs on `(5, 12)` vs. `−0.003471 pp`, `73` configs on `(5, 20)`):
- On `AB (5, 12)`, Corner Ear `q12` activates extra negative single-scar-cancelling families (`X3+X12`, `X5+X9`, `X7+X10`, `X9+X12`, each `−0.000512 pp`), pulling the Seesaw from **`91 vs. 73` (`+18` net configs)** down to **`89 vs. 86` (`+3` net configs)**.
- Meanwhile on `AB (5, 20)`, `X3+X11` and `X3+X13` (`+0.000576 pp` each) still contribute positively via `AB (5, 20)`'s five weight-6 bridges, keeping its positive side just as tall with far less negative counter-weight.

---

## 2. Complete Static `d=(4,4)` Collision `(m1, m2)` & Disjointness Table

Scanning **all** collision pairs ($d_X^{\text{er}} = 2$) on both frozen patches confirms that **no** `min(m1, m2) = 2` or edge-disjoint weight-4 bridge pair exists on `Pen_d4_mid` or `AB_2scar`:

| Patch | Collision Pair | `b4` | `(m1, m2)` | $\min(m_1, m_2)$ | S1 / S2 Boundary Exits | Edge-Disjoint? | Weight-4 Bridge Supports |
|---|---|---:|---|---:|---|---|---|
| **`Pen_d4_mid`** | `(q4, q5)` | `1` | `(1, 1)` | `1` | `S1=[18]`, `S2=[7]` | `False` | `(4, 5, 7, 18)` |
| **`Pen_d4_mid`** | `(q4, q13)` | `1` | `(1, 1)` | `1` | `S1=[21]`, `S2=[7]` | `False` | `(4, 7, 13, 21)` |
| **`Pen_d4_mid`** | `(q5, q11)` | `1` | `(1, 1)` | `1` | `S1=[18]`, `S2=[12]` | `False` | `(5, 11, 12, 18)` |
| **`Pen_d4_mid`** | `(q11, q13)` | `1` | `(1, 1)` | `1` | `S1=[21]`, `S2=[12]` | `False` | `(11, 12, 13, 21)` |
| **`AB_2scar`** | `(q10, q20)` | `1` | `(1, 1)` | `1` | `S1=[8]`, `S2=[24]` | `False` | `(8, 10, 20, 24)` |
| **`AB_2scar`** | `(q10, q12)` | `2` | `(1, 2)` | `1` | `S1=[8]`, `S2=[11, 13]` | `False` | `(8, 10, 11, 12)`, `(8, 10, 12, 13)` |

The static `d=(4,4)` drawer is now **cleanly closed** — ready to leap into **Staggered Onset Times ($t_{0,A} \ne t_{0,B}$)** for the dynamics paper!
