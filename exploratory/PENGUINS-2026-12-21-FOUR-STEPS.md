# 🐧 Four steps inside a five-position dial

21 December 2026 · Katie and Astra · exploratory transfer of [the traveller](PENGUINS-2026-12-21-TRAVELLER.md)

## Test and limits

Freeze the earlier table and start at zero. See plan.txt for the design recorded before scoring. Generate twelve new offset pairs with the existing floating-point pentagrid engine. No original parent is required. Use two shared edge-neighbour layers at each endpoint, sampling up to 400 ordered centroid pairs per field with separation at least .12. Three pairs (indices 3, 7, 11, all at shift distance .44) had no eligible centres. In the other nine, 3,600 draws yielded 3,459 paired paths after the vertex-clearance filter. All retained type strings matched a second trace at twelve decimals instead of six. The two traces share a generator. This is a sensitivity check, not independent verification.

## Discrimination for different sequences with equal counts

| Test | Actual | Fully shuffled | Shuffle only between first and last disagreement inclusive | Shuffle only mismatched column pairs |
|---|---:|---:|---:|---:|
| Original pair | 3,610/3,610 | 288790/361000 | 357364/361000 | 347816/361000 |
| New pairs | 1,040/1,126 | 90114/112600 | 101348/112600 | 97638/112600 |

Each shuffle uses 100 draws per pair. Full shuffle was added after initial scoring. The first two shuffle methods independently reorder each designated string segment, rejecting identical outputs. The last permutes mismatch columns together, fixing their positions and keeping each opposed. Artificial strings need not describe legal walks. The new actual rates varied from 131/157 to 121/121 across fields. These overlapping, sometimes reversed routes are correlated. Rates are descriptive. The comparison does not isolate a universal Penrose effect.

## Exact explanation for a class of journeys

Relabel states 0,1,2,3,4 as 0,1,3,4,2. For input b the relabelled update is s' = 3s + 4 + 2b modulo 5, checked on all ten transitions. The difference updates as Δ' = 3Δ + 2(b₁ − b₂) modulo 5. Under identical later input the multiplier cycles through 3,4,2,1. This is a clock in the comparison of dial readings, not a period in physical time or absolute states under arbitrary inputs.

If two strings differ only by swapping unlike entries separated by d indices, the final difference contains a nonzero factor times (3^d − 1) modulo 5. It vanishes exactly for d divisible by four. In the original 3,206 single swaps all gaps were 2 or 3. In the new 513 they were 2 (424), 3 (81) or 7 (8). All were detected. Multiple swaps can cancel. All 86 misses had at least four changed entries. The clock explains the single swaps, leaving open why these gaps appear and which larger patterns survive.

407 new comparisons returned to equality at least once after separating. In 350 they diverged again at least once. Steps are aligned by encounter number, not elapsed physical time. Equal states cannot separate without new unequal input. Figure A and B are selected examples from fields 2 and 10, with distinct physical paths. The second reader's zero at step 7 moves to step 9 in the comparison. The dial is supplied and motion is imposed on completed patches. No spontaneous transport or reconstruction on an expanding frontier has been demonstrated.

## Replay and next check

Run python scoretravel.py then python anatomy.py and python clockpic.py (Pillow and Lato Bold). The supplied walks.json and previous CSVs suffice. To regenerate the paths extract the previous TravellerStudy.zip and its nested studies per their instructions for tomorrow.py and its dependencies. Run OPENBLAS_NUM_THREADS=1 python newworld.py then OPENBLAS_NUM_THREADS=1 python verifynew.py before scoring. new.log rows give field, centre count, pool size, draws, clearance exclusions, usable. counts.txt columns are field, usable, equal-count different-order, detected, column shuffle hits, interior shuffle hits, diverged again, returned to equality, single swaps, detected single swaps.

Next search for a four-step single swap, varying endpoint depth and heading. Distinguish a geometric restriction from one caused by selecting shared endpoints.
