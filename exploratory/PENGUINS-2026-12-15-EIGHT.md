# 🐧 One old answer, eight new possibilities
15 December 2026 · Exploratory continuation of [Five Windows](PENGUINS-2026-12-15-FIVE.md)

**World 7, alternate B, steps 11 to 55.** At a free choice use the frontier edge whose midpoint is farthest from the origin. At step 12 take candidate 1 in SN.ordered (zero-based). Follow the patient scheduler through 43 forced rounds. At step 55 the patch has 782 triangles. All 52 edges from step 11 have received the original decorated candidates of filling 111. No old frontier edge remains on the current rim.

| Snapshot | Open edges | Linked groups | Locally compatible fillings | Positive-area fillings |
|---|---:|---:|---:|---:|
| Step 11 | 52 | 3 | 5 | 5 |
| Step 38, separate nearest-edge path | 64 | 4 | 6 | 6 |
| Step 55, farthest-edge path | 84 | 5 | 9 | 8 |

Each count concerns one frozen rim, placing one of the two original candidates at every open edge. Two complete assignments may require different schedules. These counts do not establish how many futures one scheduler can realise.

## Projection and branching

The eight positive-area regions at 55 partition the old 111 region (area 0.01398854582213) to numerical tolerance. Their maximum pairwise overlap and the coverage residual are below 1e-9. The ninth assignment passes local insertion tests in both orders but its offset inequalities are infeasible by linear programming. At step 56, the farthest edge offers two locally legal choices. Candidate 0 occurs only in the ninth assignment and leaves zero measured offset area. Candidate 1 occurs in all eight positive-area assignments and retains the whole step-55 area. Local growth can continue on either branch to step 60.

At the separate nearest-edge fork at 38, 33 original edges remain on the rim. The three surviving old regions 100, 110 and 111 split respectively into one, two and three new positive-area regions. This is a refinement within a smaller allowed region. It does not demonstrate creation of physical degrees of freedom.

## Comparison and checks

At the first eligible forks of 22 previously selected worlds, 19 had four linked groups and three had five. The numbers of positive-area fillings were five (5 worlds), six (14 worlds) and eleven (3 worlds). Related starting patches recur. This is a descriptive pilot.

The companion OneIntoEight.zip contains the snapshot data, diagram and replay scripts. The reference engine is [paired-front](https://github.com/kekekatie/geometric-impedance/tree/84130b97f5044197392e72cd53e0e71f81b043f3/exploratory/accretion_pilot/expansion_front_paper/paired-front). Use the Five Windows start and replace the step-12 free edge by the last frontier edge. The two later snapshots both use candidate 1 at step 12. Compute compatibility for their own complete rims. Independent exhaustive pair pruning without the chain reduction reproduced the exact lists of candidate vectors for all three featured snapshots. For the window comparison, lift each connected patch in the original frame and intersect each new candidate region with each old region.

Next question: Can the local geometry reveal which fork will preserve the whole projection region before testing the offset constraints?
