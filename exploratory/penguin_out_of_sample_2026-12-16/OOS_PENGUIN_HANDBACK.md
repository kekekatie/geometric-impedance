# 🐧 Out-of-Sample Penguin Replication (Beyond World 7) — Handback

*Branch: `experiment/penguin-out-of-sample-2026-12-16` (branched directly off untouched engine commit `84130b97f5044197392e72cd53e0e71f81b043f3`). Exploratory follow-up by Antigravity Neon to Astra's `PENGUINS-2026-12-15-GHOST.md`, `PENGUINS-2026-12-16-EIGHT-EDGES.md`, and `PENGUINS-2026-12-16-ONE-WORLD.md`.*

---

## 1. Motivation (Astra's Open Out-of-Sample Challenges)

All of Astra's Ghost Ninth, 8-Edge Strip, and One-World constraint-handoff discoveries lived on **World 7** (`entry_tris = 782`, `pos_area = 0.0139885458`, jam at `+43` steps). She explicitly flagged two out-of-sample questions:
1. Across fresh seeds outside World 7, does a window-empty branch ever reach another free choice (`guess`) before jamming, and do strictly window-positive sibling controls ever jam?
2. Does a completely different non-World-7 fork exhibit the same single-world constraint-handoff accuracy (`singleton → binary → singleton`) and the **half-speed head-on collision delay law** when a single mid-chain tile is withheld?

---

## 2. Part 1 — 24-World Out-of-Sample Census (`k ∈ 0..24 \ {7}`)

Scanning `24` fresh worlds (`k = 0..24`, excluding World 7; both initial arms `A` and `B`; up to `25` entry steps, LP window checks on patches `≤ 650` triangles, followed forward up to `45` steps with window-positive controls kept strictly window-positive on subsequent guesses):

| Metric | Count | Notes |
|---|---:|---|
| Fresh worlds scanned (`k ≠ 7`) | `24` | `paired_front.common_state(k, centres(80)[k])` |
| Window-empty / window-positive sibling forks found | `3` | `w=1B`, `w=5B`, `w=21B` (all step 17, `271` tris, `parent_area = 0.0366224884` — **1 distinct local entry geometry** recurring by Penrose local isomorphism, distinct from World 7's `782`-tri fork) |
| Window-empty branches reaching another `guess` before jam | **`0 / 3`** | All 3 ran pure forced directly to a local jam at **`+25` steps** |
| Strictly window-positive sibling controls jamming | **`0 / 3`** | All 3 reached a fresh `guess` at `+9` steps and continued without jamming (`w=5B` only jammed in an earlier unconstrained run after a later random guess emptied its window) |

---

## 3. Part 2 — Single-World Handoff Detector & Half-Speed Delay Law on `World 1B`

Running Astra's exact single-world constraint-handoff detector (`singleton → binary → singleton`, 6-decimal location keys, full-coordinate legality checks) on the non-World-7 `World 1B` trajectory (`271` entry triangles, jam at `+25` steps):

| Metric | Astra's World 7 (`12-16-ONE-WORLD`) | **Out-of-Sample `World 1B` (this run)** |
|---|---|---|
| Entry patch size / causal delay to jam | `782` tris / `+43` steps | **`271` tris / `+25` steps** |
| Single-world handoff accuracy | `589 / 590` (`99.83%`) | **`147 / 149` (`98.66%`)** |
| Longest confirmed constraint chain | `50` transfers | **`25` transfers** (entire causal delay) |
| Jam-feeding chain tested | `19` edges (withheld 10th tile) | **`9` edges** (steps `16..24`, withheld step `20`) |
| **Jam step for delay `h = 0..7`** | `99, 99, 100, 100, 101, 101, 102, 102` (`99 + ⌊h/2⌋`) | **`25, 26, 26, 27, 27, 28, 28, 28`** (`25 + ⌈h/2⌉` for `h = 0..6`, saturating at `28` for `h = 7`) |
| Blocked-edge counts (`h = 0..7`) | `1, 3, 3, 1, 1, 2, 2, 2` | **`2, 2, 2, 1, 1, 5, 5, 2`** |

### Key Takeaway (Honest Scope)
- **Out-of-sample replication succeeded on a distinct fork geometry (`271` tris vs. `782` tris):** Both the near-100% single-world constraint-handoff predictability (`147/149 = 98.66%`) and the **half-speed head-on collision law** (`+1` jam step per `2` batches of mid-chain delay, here `25 + ⌈h/2⌉` for `h = 0..6`, matching Astra's integer vs. half-integer meeting-parity formula) replicate cleanly outside World 7!
- **Saturation at `h = 7`:** Holding the step-20 tile back for 7 batches saturates the jam step at `28` (blocked-edge count drops from `5` to `2`), consistent with an opposing or secondary constraint front reaching its blockage before the delayed front arrives.
- **Scope note:** Although `24` worlds were scanned, the 3 early window-empty forks found (`w=1B`, `w=5B`, `w=21B`) share one locally isomorphic `271`-triangle entry neighborhood. Finding *additional* distinct non-World-7 entry geometries (by scanning deeper entry horizons or larger `world_ids` up to `79`) is a natural next step for a full multi-geometry pre-registration.

---

## 4. Reproduce

```bash
git checkout experiment/penguin-out-of-sample-2026-12-16
cd exploratory/penguin_out_of_sample_2026-12-16
python run_oos_penguin_hunt.py
```
Machine-readable output saved in `results/oos_penguin_hunt.json`.
