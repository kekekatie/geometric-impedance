# Moving-Seam Control (`1 | 2` vs. `2 | 3` vs. `3 | 4`) — Handback

*Branch: `experiment/staggered-onset-d4-2026-12-11`. Pre-registered protocol (`M1`, `M2`, `M3`) frozen before scoring in commit [`212e9a8`](https://github.com/kekekatie/geometric-impedance/commit/212e9a8). Holds the 5-round physical window `t ∈ {0, 1, 2, 3, 4}` (`T = 5`, `w_dec = 3`, `p = 0.001`, exhaustive $k \le 2$, `nd_infer.py` and `nd_surface.py` untouched) and `thick` decoder 100% fixed, shifting only `thin`'s archive/live seam (`N_arch = 2` vs. `3` vs. `4`). Exact Known-$(t_A, t_B)$, unframed, background-corrected `X_A + X_B` scoring: **304 full-table + fresh-simulation spot checks, 0 mismatches**, `max_posterior_difference = 1.11e-16`.*

- **Zero-loss backgrounds $G(\varnothing)$ by seam:**
  - `Pen_d4_mid`: `1 | 2` (`N_arch=2`): `+0.002334 pp` | `2 | 3` (`N_arch=3`): `+0.007003 pp` | `3 | 4` (`N_arch=4`): `+0.016615 pp`
  - `AB_2scar`: `1 | 2` (`N_arch=2`): `+0.001919 pp` | `2 | 3` (`N_arch=3`): `+0.005758 pp` | `3 | 4` (`N_arch=4`): `+0.013051 pp`

---

## 1. M1 — Seam-Following Arrow of Time

### A. Fixed Scars at `(1, 2)` vs. `(2, 1)`: Baseline Seam `2 | 3` (Inside Archive) → Shifted Earlier to `1 | 2` (Straddling Seam)

| Pair (`n`) | Seam `2 | 3` (`N_arch=3`, archive) $\Delta_{\text{arrow}} = (1,2)−(2,1)$ | **Seam `1 | 2` (`N_arch=2`, straddling): `(1,2)`** $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Seam `1 | 2` (`N_arch=2`, straddling): `(2,1)`** $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Seam `1 | 2`: $\Delta_{\text{arrow}}$** | M1 Check |
|---|---:|---:|---:|---:|---|
| **`Pen_coll`** `(q4,q5)` (`26`) | `+0.000000 pp` | `−0.000206` (`0.400×`) | `−0.000206` (`0.400×`) | **`+0.000000 pp`** | **MISS** (stayed 0) |
| **`Pen_touch`** `(q3,q9)` (`26`) | `+0.000000 pp` | `−0.000000` (`1.000×`) | `+0.000000` (`1.000×`) | **`−0.000000 pp`** | **MISS** (stayed 0) |
| **`AB_coll2`** `(q10,q12)` (`31`) | `+0.000000 pp` | `+0.000064` (`1.018×`) | `+0.000000` (`1.000×`) | **`+0.000064 pp`** | **CONFIRMED** (`> 0`) |
| **`AB_touch`** `(q5,q12)` (`31`) | `+0.000000 pp` | `+0.000256` (`1.143×`) | `+0.000128` (`1.071×`) | **`+0.000128 pp`** | **CONFIRMED** (exact match!) |

### B. Fixed Scars at `(2, 3)` vs. `(3, 2)`: Baseline Seam `2 | 3` (Straddling Seam) → Shifted Later to `3 | 4` (Swallowed by Archive)

| Pair (`n`) | Seam `2 | 3` (`N_arch=3`, straddling) $\Delta_{\text{arrow}} = (2,3)−(3,2)$ | **Seam `3 | 4` (`N_arch=4`, archive): `(2,3)`** $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Seam `3 | 4` (`N_arch=4`, archive): `(3,2)`** $\Delta G^{\text{true}}$ ($R^{\text{true}}$) | **Seam `3 | 4`: $\Delta_{\text{arrow}}$** | M1 Check |
|---|---:|---:|---:|---:|---|
| **`Pen_coll`** `(q4,q5)` (`26`) | `+0.000069 pp` | `+0.361955` (`165.7×`) | `+0.362023` (`189.3×`) | **`−0.000069 pp`** | **PARTIAL / 1-quantum $k=2$ residual** |
| **`Pen_touch`** `(q3,q9)` (`26`) | `−0.000069 pp` | `−0.002197` (`0.886×`) | `−0.002197` (`0.889×`) | **`+0.000000 pp`** | **CONFIRMED** (exact 0) |
| **`AB_coll2`** `(q10,q12)` (`31`) | `+0.000256 pp` | `+0.352694` (`13.06×`) | `+0.352630` (`13.25×`) | **`+0.000064 pp`** | **PARTIAL / 1-quantum $k=2$ residual** |
| **`AB_touch`** `(q5,q12)` (`31`) | `+0.000128 pp` | `+0.001024` (`1.052×`) | `+0.001024` (`1.053×`) | **`+0.000000 pp`** | **CONFIRMED** (exact 0) |

**Verdict on M1 (partially supported with two informative boundary revelations):**
1. **At Seam `1 | 2` (`N_arch = 2`):** Both Ammann–Beenker pairs turned ON with the exact predicted positive signs (`AB_coll2: +0.000064 pp`, `AB_touch: +0.000128 pp`), whereas both Penrose pairs stayed at exact `0.000000 pp` — showing that Penrose's seam asymmetry requires at least `N_arch = 3` archived rounds (with `N_arch = 2`, `t = 1` has only a single preceding round `t = 0`).
2. **At Seam `3 | 4` (`N_arch = 4`):** Both touching pairs collapsed cleanly to exact `0.000000 pp`, while both colliding pairs kept a single-quantum $k=2$ residual (`Pen_coll: −0.000069 pp`, `AB_coll2: +0.000064 pp`, `< 0.02%` of total excess; their $k=1$ channels are strictly identical to 16 digits). Unlike `(1, 2)` inside `{0, 1, 2}`, `(2, 3)` inside `{0, 1, 2, 3}` is **not symmetric relative to the archive/live seam**: `t = 2` is interior while `t = 3` sits directly adjacent to the live round `t = 4`, reproducing the same seam-adjacency effect previously seen in `Pen_coll (1, 1)` vs. `(2, 2)` under Seam `2 | 3`.

---

## 2. M2 — Seam-Following $k=1$ Cliff & Exact $N_{\text{arch}} / (N_{\text{arch}} - 1)$ Law

| Pair | Fixed `(1,2)/(2,1)` at Seam `2 \| 3` (`N_arch=3`): **$k=1$** / Total | Fixed `(1,2)/(2,1)` at Seam `1 \| 2` (`N_arch=2`): **$k=1$** / Total | Fixed `(2,3)/(3,2)` at Seam `2 \| 3` (`N_arch=3`): **$k=1$** / Total | Fixed `(2,3)/(3,2)` at Seam `3 \| 4` (`N_arch=4`): **$k=1$** / Total | Fixed `(2,2)` at Seam `3 \| 4` (`N_arch=4`): **$k=1$** / Total | **$k=1$ Ratio `(2,3)/(2,2)` at `N_arch=4`** |
|---|---|---|---|---|---|---:|
| **`Pen_coll`** | **`+0.205762`** / `+0.273457` | **`0.000000`** / `−0.000206` | **`0.000000`** / `−0.000206`, `−0.000275` | **`+0.274350`** / `+0.361955`, `+0.362023` | **`+0.205762`** / `+0.270093` | **`1.333333×` (exact `4/3`)** |
| **`AB_coll2`** | **`+0.191733`** / `+0.268759` | **`0.000000`** / `+0.000064`, `0.000000` | **`0.000000`** / `+0.000384`, `+0.000128` | **`+0.255644`** / `+0.352694`, `+0.352630` | **`+0.191733`** / `+0.260442` | **`1.333333×` (exact `4/3`)** |

**Verdict on M2 (100% confirmed to 16 decimal places):**
- **The $k=1$ cliff follows the seam cleanly:** shifting the seam into `(1, 2)` switches $k=1$ OFF to exact `0.000000 pp` on both tilings; shifting the seam past `(2, 3)` switches $k=1$ BACK ON to `+0.274350 pp` (`Pen_coll`) and `+0.255644 pp` (`AB_coll2`).
- **Exact $N_{\text{arch}} / (N_{\text{arch}} - 1)$ counting law verified:**
  - Simultaneous scars inside an $N_{\text{arch}}$-round archive rescue $(N_{\text{arch}} - 1)$ rounds (`+0.137175` → `+0.205762 pp` on `Pen_coll`; `+0.127822` → `+0.191733 pp` on `AB_coll2`).
  - Staggered scars inside an $N_{\text{arch}}$-round archive rescue all $N_{\text{arch}}$ rounds (`+0.205762` → `+0.274350 pp` on `Pen_coll`; `+0.191733` → `+0.255644 pp` on `AB_coll2`).
  - Notice that simultaneous `(2, 2)` at `N_arch = 4` (`3` rescued rounds) matches staggered `(1, 2)` at `N_arch = 3` (`3` rescued rounds) **to all six decimal places** (`+0.205762 pp` and `+0.191733 pp`), and the staggered-over-simultaneous ratio shifts cleanly from exact **`3/2 = 1.500000×`** (`N_arch = 3`) to exact **`4/3 = 1.333333×`** (`N_arch = 4`) on both tilings!

---

## 3. M3 — `AB_touch` Follows the Seam Identically & Hits Exact `4/3` Inside the Archive

| Regime | Cell(s) | $\Delta G^{\text{true}}$ (`pp`) | $R^{\text{true}}$ | $\Delta_{\text{arrow}}$ (`pp`) |
|---|---|---:|---:|---:|
| **Seam `1 \| 2` (`N_arch=2`, straddling)** | `(1, 2)` / `(2, 1)` | `+0.000256` / `+0.000128` | **`1.143×`** / `1.071×` | **`+0.000128 pp`** |
| **Seam `2 \| 3` (`N_arch=3`, archive)** | `(1, 1)` vs. `(1, 2)/(2, 1)` | `+0.000256` vs. `+0.000512` (`2.000×`) | `1.027×` vs. `1.052×` | **`+0.000000 pp`** |
| **Seam `2 \| 3` (`N_arch=3`, straddling 1-beat)** | `(2, 3)` / `(3, 2)` | `+0.000384` / `+0.000256` | `1.075×` / `1.051×` | **`+0.000128 pp`** |
| **Seam `2 \| 3` (`N_arch=3`, straddling 2-beat)** | `(1, 3)` / `(3, 1)` | `+0.000640` / `+0.000512` | `1.122×` / `1.097×` | **`+0.000128 pp`** |
| **Seam `3 \| 4` (`N_arch=4`, archive)** | `(2, 2)` vs. `(2, 3)/(3, 2)` | `+0.000768` vs. `+0.001024` (**`1.333333×` = exact `4/3`**) | `1.039×` vs. `1.052×` | **`+0.000000 pp`** |

**Verdict on M3 (100% confirmed — plus a bonus exact `4/3` law on pure $k=2$):**
- Whenever `AB_touch` straddles ANY seam (`1 | 2` or `2 | 3`, 1-beat or 2-beat), its order asymmetry locks to **exact `+0.000128 pp`**, and whenever it is swallowed inside ANY archive (`2 | 3` or `3 | 4`), its order asymmetry collapses to **exact `+0.000000 pp`**.
- Inside the archive, even `AB_touch`'s pure-$k=2$ excess steps in exact integer multiples of `0.000256 pp`: `1 → 2` (`2.000×`) at `N_arch = 3`, and `3 → 4` (**exact `4/3 = 1.333333×`**) at `N_arch = 4`!
