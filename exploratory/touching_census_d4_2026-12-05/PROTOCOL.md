# Pre-Registered Protocol: Touching-Pair Census on `d=(4,4)` Aperiodic Patches

*Branch: `experiment/touching-census-d4-2026-12-05`. Frozen before scoring. Uses the calibrated **known-onset, unframed, background-corrected** same-species (`X_A + X_B`) microscope (`nd_infer.py` untouched, `p = 0.001`, exhaustive $k \le 2$, `0` full-table mismatches).*

---

## 1. Scientific Question
In Paper 4 (`27cf90e`), our two touching pairs landed on opposite sides of the `1.0000×` calibrated zero floor:
- `Pen_touch (q3, q9)` (`b5=0, b6=0, ovR1=0, ovR12=3`): **`0.8841×`** (`−0.001098 pp`, unexpected sub-additive screening)
- `AB_touch (q5, q12)` (`b5=2, b6=3, ovR1=0, ovR12=3`): **`1.0267×`** (`+0.000256 pp`, mild super-additive lift)

With only one pair per tiling, we could not yet separate **tiling identity** from **Ring-2 overlap screening** and **weight-5 logical bridge lift**. This census samples **15 touching pairs** across both tilings (all 9 touching pairs on `Pen_d4_mid` + a 6-pair stratified ladder on `AB_2scar` spanning `b5 = 0, 1, 2` and `ovR1 = 0, 1`).

---

## 2. Pre-Registered Pair Menu
- **`Pen_d4_mid` (`n=26`, all 9 touching pairs):**
  - `(b5=0, b6=0)`: `(4,9)` (`ovR12=1`), `(5,9)` (`ovR12=1`), `(3,9)` (`ovR12=3`, baseline cross-check)
  - `(b5=0, b6=1)`: `(3,13)` (`ovR12=4`), `(3,5)` (`ovR12=5`), `(5,13)` (`ovR1=1, ovR12=5`)
  - `(b5=0, b6=2)`: `(3,11)` (`ovR12=4`), `(3,4)` (`ovR1=1, ovR12=5`), `(4,11)` (`ovR1=1, ovR12=5`)
- **`AB_2scar` (`n=31`, 6-pair stratified ladder):**
  - `(b5=0, b6=0)`: `(5,17)` (`ovR12=1`), `(10,17)` (`ovR12=2`), `(5,10)` (`ovR12=4`)
  - `(b5=0, b6=1)`: `(12,20)` (`ovR1=1, ovR12=5`)
  - `(b5=1, b6=5)`: `(5,20)` (`ovR12=3`)
  - `(b5=2, b6=3)`: `(5,12)` (`ovR12=3`, baseline cross-check)

---

## 3. Pre-Registered Directional Hypotheses
- **C1 (Tiling-Independent Zero-Bridge Screening):** High-overlap zero-bridge pairs on Ammann–Beenker (`AB (5,10)`, `ovR12=4, b5=0`) will also show sub-additive screening ($R^{\text{true}} < 1.0000\times$), proving screening is a geometric overlap effect rather than a Penrose-only quirk.
- **C2 (Monotonic Weight-5 Bridge Lift on `AB_2scar`):** Across fixed `ovR1=0, ovR12=3..4` on `AB_2scar`, $R^{\text{true}}$ will climb monotonically with weight-5 bridge count: `b5=0 (5,10)` $<$ `b5=1 (5,20)` $<$ `b5=2 (5,12)`.
- **C3 (Ring-1 Touching Off-Route):** Sharing a Ring-1 Z-face (`ovR1=1, ovR12=5`) without a weight-4 collision (`Pen (5,13),(3,4),(4,11)` and `AB (12,20)`) will exhibit strong screening ($R^{\text{true}} < 1.0000\times$) when `b5 = 0`.
