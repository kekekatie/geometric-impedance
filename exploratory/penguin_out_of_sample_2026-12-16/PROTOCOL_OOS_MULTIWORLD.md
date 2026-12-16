# Pre-Registered Protocol: Multi-World Out-of-Sample Replication of Finite-Speed Constraint Collisions & Redundant Agreement

**Branch:** `experiment/penguin-out-of-sample-2026-12-16` (off untouched engine commit `84130b97f5044197392e72cd53e0e71f81b043f3`)  
**Status:** FROZEN before running `worlds 25..79` and the `World 1B` Agreement check  
**Target Paper:** *When Space Becomes a Clock: Finite-Speed Causality and Head-On Constraint Collisions in Growing Penrose Tilings*

---

## 1. Pre-Registered Scope & Questions

Extending our initial `worlds 0..24` (`k ≠ 7`) scout (`3391d4a`, which discovered `World 1B` at `entry_tris = 271`, `jam = +25`, `147/149` handoffs, and exact half-speed delay `[25, 26, 26, 27, 27, 28, 28, 28]`), we scan the held-out wedge range **`k ∈ 25..79`** (`55` fresh worlds) plus run an out-of-sample **Agreement** (`two-sided redundant neighbour`) check on `World 1B` and any newly discovered distinct fork geometries.

### Pre-Registered Predictions (P1–P4)
- **P1 (No free-choice escape after window loss in early forks):** Across all newly found window-empty / window-positive sibling forks in `k ∈ 25..79` (entry patches `≤ 650` triangles, followed up to `45` steps), window-empty arms will jam by forced propagation without reaching a subsequent free choice (`guess`), while strictly window-positive sibling controls will record `0` jams in the same horizon.
- **P2 (Distinct fork geometries & high single-world handoff accuracy):** For every newly discovered *distinct* entry geometry (`(entry_tris, jam_step, parent_area)` distinct from both World 7 and World 1B) with causal delay `≥ 10` steps, Astra's single-world constraint-handoff detector (`singleton → binary → singleton`) will exceed `95%` next-batch confirmation accuracy.
- **P3 (Half-speed delay law out-of-sample):** On every distinct non-World-7 jamming geometry with a jam-feeding chain of length `≥ 6`, withholding the mid-chain tile for `h = 0..7` batches will produce a sub-unit / half-speed delay staircase (`ΔT ≈ floor(h/2)` or `ceil(h/2)` before saturation), rather than unit-speed (`+h`) or zero-shift behavior. (Any exception or saturation is explicitly reported.)
- **P4 (Out-of-sample Redundant Agreement):** On `World 1B` (and any newly discovered distinct jamming trajectories), scanning all frontier binary edges for two-sided individually decisive neighbour pairs (Astra's `12-16-AGREEMENT` test) will find redundant agreeing pairs (`100%` agreement between the two neighbours, `0` conflicts on two-sided decisive pairs, and `100%` survival in the actual next batch).
