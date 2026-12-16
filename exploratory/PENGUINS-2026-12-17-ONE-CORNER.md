# 🐧 One corner, two competing triangles

17 December 2026 · [Matched ripple study](PENGUINS-2026-12-17-RIPPLE-CONTROLS.md) · [Engine](https://github.com/kekekatie/geometric-impedance/commit/84130b97f5044197392e72cd53e0e71f81b043f3)

## A local conflict

World 7, four selected comparison replays at two distinct positions. On the original step-98 patch the builder finds two edges with teal as their only candidate and one with purple as its only candidate. Place either triangle by itself before anything else. The opposite proposal becomes illegal and its source edges have zero candidates, in both directions at both sites.

Their only common vertex already contains 216 degrees. Teal adds 36 and purple 72, leaving 36 unoccupied with no angular overlap. The combined decorated sequence fails the engine's vertex rule. The missing 36 degrees alone do not explain the conflict.

## A reversible intervention on the input

Under the usual scheduling rule, teal wins. Remove only gold from the step-98 input. One teal edge disappears, the other has two candidates. Teal remains legal at the scan but loses its compulsory status. Purple now wins. Gold does not touch the contested corner.

| Delay history and row | Initial omission step | Batches to 99 | Initial omission to teal, scale units | Missing at 98 in affected copy | Single restorations returning teal |
|---|---:|---:|---:|---:|---:|
| 0, 2 | 74 | 25 | 10.659 | 19 | 1 |
| 0, 3 | 74 | 25 | 10.659 | 19 | 1 |
| 0, 26 | 89 | 10 | 8.057 | 4 | 1 |
| 2, 0 | 64 | 35 | 9.041 | 17 | 1 |

Restore each missing triangle alone to its delayed input, recompute the entire batch, and check the proposals and placements of the two competitors. All tested additions were legal. Only restoring gold returned the original winner in each case. This is a local outcome, not recovery of the whole world. These are direct edits of recorded states, without a claim that every edited state arises through uninterrupted forced growth. The earlier order test showed that reversing the last batch can also give purple in the original.

## Away from the first jam

For each of eight related delay histories, start at its earliest saved state (56 through 63) and test every transition through 99. Freeze the list of distinct decorated proposals at the start of each batch, then recheck legality in original and reverse orders. All 316 forward replays matched the recorded additions. In the 308 earlier batches every one of 12,503 proposals was accepted and the two orders gave identical sets. In the eight batches entering step 99 all eight sets changed with order and nine proposals were skipped under the usual order. No blocked edges were present at the start of those scans.

This distinguishes an order-sensitive first blockage in these trajectories. It does not test all permutations, establish an advance forecast, or show that every possible growth history behaves this way. A useful next test would sample unrelated worlds both with and without a first blockage.
