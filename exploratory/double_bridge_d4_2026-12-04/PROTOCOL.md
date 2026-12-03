# Pre-Registered Protocol: Claude's `{4:2}` Double-Bridge Collision Test on `d=(4,4)`

*Branch: `experiment/double-bridge-d4-2026-12-04`. Frozen before scoring.*

## 1. Scientific Question
In Paper 4 (`27cf90e`), both single-bridge Same-Route Collisions (`{4:1}`) produced nearly identical known-onset, unframed, background-corrected same-species (`X_A + X_B`) excess archive gain—within 2.3% of each other across two different aperiodic tilings:
- `Pen_coll (q4, q5)` (`b4 = 1`, `ovR1 = 1`): **`+0.181561 pp`** (`90.64×`)
- `AB_coll (q10, q20)` (`b4 = 1`, `ovR1 = 1`, `b5 = 7`, `ovR12 = 5`): **`+0.177531 pp`** (`13.22×`)

**Claude's Quantization Question:** Is collision excess quantized per weight-4 bridge? On the exact same `AB_2scar` (`n=31`) patch, the collision pair **`AB_coll2 (q10, q12)`** shares the exact same `q10`, `ovR1 = 1`, `ovR12 = 5`, and `b5 = 7` as `AB_coll (q10, q20)`, while **doubling the weight-4 bridge count from `b4 = 1` to `b4 = 2`**!

## 2. Pre-Registered Prediction
- **Q1 (Bridge Quantization):** If collision excess scales linearly per weight-4 bridge, `AB_coll2 (q10, q12)` (`b4 = 2`) will produce roughly **double** the single-bridge excess: **`~+0.35–0.36 pp`** (both in total excess and in the dominant $k=1$ sector, vs. `+0.1775 pp` total / `+0.1278 pp` $k=1$ for `AB_coll`).
- **Q2 (Alternative — Saturation / Interference):** If overlapping weight-4 bridges share edges or interfere, the excess will land cleanly sub-linear (`< 2×`, e.g., `1.3×–1.7×`) rather than doubling.
