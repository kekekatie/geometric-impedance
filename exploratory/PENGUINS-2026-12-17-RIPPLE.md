# 🐧 Agreement ripple • 17 December 2026

[Previous Agreement bookmark](PENGUINS-2026-12-16-AGREEMENT.md) · [Engine revision](https://github.com/kekekatie/geometric-impedance/commit/84130b97f5044197392e72cd53e0e71f81b043f3)

Can two neighbours be interchangeable for a central triangle while their timing still matters elsewhere? In these World 7 replays, yes.

## What changed

Take the first observation of each of 49 distinct central edges in delay-file and row order, from 310 overlapping occurrences in eight related histories. The 49 neighbour pairs were distinct within their history and step. These are related cases from one world. At the end of the batch that supplied both neighbours, omit teal in one copy and gold in the other. Keep every other placement. Immediately allow both to grow back. Scan once per batch, collect all unique forced candidates and add them in engine order if still legal. No discretionary choices or repairs.

## What happened

After one batch all 49 pairs contained both neighbours and the same decorated centre. All 49 pairs still differed elsewhere. The symmetric difference contained one triangle in 18 cases, two in 26 and three in five.

| First match of the whole decorated patch | Cases |
|---|---:|
| Batches 2 through 8 | 38 |
| Batch 12 | 4 |
| Batch 19 | 1 |
| Batch 21 | 2 |
| Blocked edge encountered before a match | 4 |

The first 45 matches occurred without advancing through a blocked edge. For the other four, a separate diagnostic kept filling forced positions elsewhere while skipping blocked edges. All four first had a block at absolute step 99. Two matched at relative batch 14. Two remained different at step 110, the end of the record. The blocked-edge sets agreed between arms at every scan. No claim of indefinite persistence.

In the film (delay 0, row 2, steps 74–95), the centre matched at batch 1. Across the intervening batches 61 distinct decorated triangle positions differed at some point. The farthest centroid was 6.689 engine length units from the central centroid. The patches matched at batch 21.

## The control that matters

Across all 312 paired batch outputs, each copy was a subset of the unedited patch at the corresponding step. Every whole-patch match also matched that reference. The observed ripple consists of differences in timing. We found no off-reference tile during observation. Matching uses decorated triangle sets at engine coordinate precision, ignoring insertion order and timestamps. Equality here does not guarantee equivalent future scheduling.

This exploratory test measures the effect of delaying different neighbours. It does not establish that the centre transmits the effect or that Agreement sites are special. Next control — compare matched delays elsewhere on the same rim where the two neighbours do not settle a shared centre. Measure time to match and maximum reach before blockage.
