# 🐧 Seven triangles and a clock without a diary

15 December 2026 · World 7 exploratory follow-up to [Two starts](PENGUINS-2026-12-15-TWO-STARTS.md)

At step 63 the eight earlier delays (0–7) give eight nested sets of decorated triangles. They contain 851 common triangles and up to 49 more. Two separate seven-position strips in the variable part each read out 7 minus the delay by occupancy. A strip means a sequence touching at least at corners. Only the first strip requires consecutive edge contact. By step 70 all 49 original variable positions are occupied in every run.

## Read versus intervene

On a fresh copy of the shared 851, add the first j positions of one strip, in order, then run the ordinary forced batches, ignoring empty menus to follow the later target. Both interventions check legality and attachment. Full patches restart in sorted decorated-key order.

| j | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Southern edge, first strip |106|106|106|106|106|106|106|106|
| Southern edge, second strip |106|105|104|103|102|101|100|99|
| Northern edge, both strips |99|99|99|99|99|99|99|99|
| First blockage after compact restart, elapsed |43|42|41|40|39|38|37|36|

The full-patch numbers use step 63 as the starting label. This is an intervention, not an assertion that these modified patches arise under the original scheduler. For a further control, placing the seventh triangle alone on the 851 did not reproduce the southern target by step 114. The specified arrangement matters.

## Compact restart

Keep only the 61 common triangles whose rounded-key centroid has y < −0.15. Add the same j positions of strip two. Rebuild *all* exposed edges including cut edges. No historical menu, step label, sealed boundary or original patch is supplied to the restart. In standard order the first blocked edge is the original southern target for all eight starts. Reversing deduplicated proposal order in each batch leaves the first blocked batch unchanged but gives three blocked edges instead of one, excluding that target. Even the 61 triangles alone touch through vertices, with six edge-connected components. This is a cropped arrangement and a new initial condition. It does not reproduce the whole original world. A tighter 37-triangle background failed to produce the target through 43 batches in both endpoint tests. Minimality is open.

## Following the information

A separate fitted reader compares occupied positions on two reflected paths of 44 triangle sites, one per growth batch. The paths were selected using placement histories of the extreme delays 0 and 7. The difference in occupancy counts reads the original delay from a single snapshot at each step 63–99, including all six intermediate delays (222 intermediate snapshots). This is a calibrated reader within one family. Neither the search nor the timing relation is a universal law. All parameter choices and examples are exploratory. A useful next challenge is to test a reader on other forks and vary the batch convention.

## Replay

Use the companion package's seed.json and restart.py for the compact result. They are independent of all generated history files. The engine is pinned to 84130b97f5044197392e72cd53e0e71f81b043f3. The target coordinates are used only for checking the result.
