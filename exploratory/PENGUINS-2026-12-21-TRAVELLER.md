# 🐧 The traveller between agreements

21 December 2026 · Katie and Astra · exploratory follow-up to [Cousins](PENGUINS-2026-12-20-COUSINS.md)

On the two completed patches, draw a straight segment from each of the 270 original triangle centroids to the same previously illustrated radius-four centre. Read each crossed triangle once, including endpoints, using only its type (0 or 1). Motion is prescribed. The traveller is a finite-state reader, with no clock, coordinates, world label or memory outside the dial.

Exact rational clipping on six-decimal engine coordinates gave 270 paired traces. Regenerating from the offset grids at twelve decimals changed five pairs. After that check we excluded seven segments passing within 0.000002 coordinate units of a vertex, including all five. This is a sensitivity filter, not a preregistered test. All 263 retained type sequences differ across worlds and end with at least five identical physical triangles.

## How many dial positions?

73 retained pairs have the same counts of each type but different order. Score a pair if the two final states differ, starting both at 0. This tests pairwise discrimination given the route, not a universal classifier of which world a traveller occupies.

| States | Rules tried | Best single rule on 73 | Pairs separable if rules may vary |
|---|---:|---:|---:|
| 2 | 16 | 0 | 0 |
| 3 | 729 | 35 | 67 |
| 4 | 65,536 | 70 | 73 |
| 5 | One successful witness suffices | 73 | 73 |

For n states we exhausted all n^(2n) deterministic time-independent tables through n=4. Initial state 0 is without loss by relabelling. One state cannot separate anything. Five is therefore minimal for one fixed rule on this set. The witness was found by seeded search on these data. For current states 0,1,2,3,4, type 0 sends them to 3,4,2,1,0 and type 1 to 1,3,0,2,4. Both permute states. Once two readings differ, any shared suffix preserves their difference. Reversibility was selected by the successful search, not derived from tiling dynamics.

Route 176 has 13 zeros and 17 ones in each patch. Its last 17 tiles coincide. It ends at 1 versus 3. This is one of six retained pairs that no three-state rule separates. Traveller.png shows the physical route rotated horizontally and dial readings by encounter index.

## Transfer without retuning

We checked the farthest other radius-four centre first (124/124), then all 27 other centres including it, applying the same clearance and complete edge-crossing checks. Of 6,979 retained pairs the dial separated all 3,537 equal-count, different-order pairs. Across all retained pairs it separated 6,055, missing 924. On the original destination it separated 239/263 overall. These are highly related routes on the same two patches. No independence, universal law or special role of fivefold symmetry is established. Next test new offset pairs, then look for which type strings geometry excludes.

## Replay

In a clean directory use Python 3.11+ with assertions. The supplied routeinput.json is sufficient. Run python traveller.py, python stable.py, python dials.py, python five.py, python remaining.py in order. Optional python journey.py uses Pillow and Lato Bold. The original input export and optional python fine.py need the nested CousinsStudy.zip replay through comparec.py with its dependencies. Run python -c 'import traveller; traveller.export()' only for that regeneration. See fine.log for the sensitivity check. The initial 270 routes are in routes.csv, the selected 263 in stable.csv, and the other centres in remaining.csv.
