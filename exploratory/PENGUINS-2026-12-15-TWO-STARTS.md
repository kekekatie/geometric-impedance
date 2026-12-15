# 🐧 Two starts and a delayed echo

15 December 2026 · exploratory World 7 follow-up to [The Ghost Ninth](PENGUINS-2026-12-15-GHOST.md)

The first northern jam was unnecessary for the southern one. Freezing growth north of y = 0 before the collision reproduced the southern blocked edges through step 119 under both tested within-batch orders. The new intervention moves upstream to the starting placements.

## Swap the start

Reflect the step 55 patch onto itself, preserving decorated triangle labels (842 triangles at step 72 are also symmetric). Start the window-incompatible move on the last sorted edge at step 56, or start its reflected counterpart instead. Propagate the usual deduplicated singleton batches. After a jam, skip empty menus to observe the remaining frontier. Record blockages after placements, one step before a normal scheduler would report them. Compare edges by unordered endpoint keys rounded to six decimals.

Both histories contain both starting tiles by step 63. Whichever was absent became compulsory then. The 3,659 triangles at step 119 in each history are exact reflected sets under engine keys. They share 3,376 triangles in unreflected coordinates. Of 43 blocked edges in each, 36 coincide in position. All 36 shift their first blocked batch by seven, 18 in each direction. The original two target edges reverse from steps 99 and 106 to 106 and 99.

## Change the delay

Insert the reflected tile at the start of the batch d steps after the first, rechecking the scheduled batch's remaining proposals for legality. At zero put both in the same batch. These are deliberately timed local interventions, overriding the usual scheduler for early insertions. Then propagate forced batches only, ignoring empty menus. No projection test controls the dynamics.

| Delay d | Upper target | Lower target |
|---|---|---|
| 0–7, every integer | 99 | 99 + d |

Targets in rounded coordinates are ((1.057058, 0.218847), (1.077302, 0.225425)) and ((0.865300, −0.371323), (0.877812, −0.388544)). The same delay relation holds for all 195 shared-edge observations due through 110 over these eight runs, using the earlier of the two mirror times plus d for edges later in the original run. No other shared edges arrived early.

## Take the window-preserving sibling

Starting the compatible alternative at either reflected location gives the same 842 decorated triangles and all 92 identical edge menus at step 72. The next two individually window-infeasible moves among 184 candidates are on zero-based sorted edges 87 and 90. Their two forced runs block first after step 97. Through 117 neither reproduces any of the original 43 blocked edges. The new pair shares 14 blocked edges out of 17 each, all shifted by three. At step 73 start the edge 87 move, inserting the edge 90 move after d = 0, 1, 2 or 3 batches. The two first edges on each side block at 97 and 97 + d respectively. All 51 shared-edge observations due by 105 match the same timing rule. The compatible alternatives converge to the same 866 decorated triangles and 98 menus at step 81.

## Limits

A scripted replay offering original later tiles wherever legal after swapping step 56 can reproduce both old targets, but loses window feasibility again. The original move is therefore not necessary under arbitrary replay. The interventions establish timing sensitivity within these histories. No earliest unique ancestor, long-range physical signal, universal timing law or independence of the four memory capacities has been established. Shared edges were selected retrospectively, counts are correlated, both forks are from the same world and both use one batch convention. A useful challenge is to break reflection symmetry and change scheduling independently.
