# 🐧 When do the neighbours know? · 30 December 2026

Start at the wrong A16 tile. A strip can carry it for another 84 crossings. Fill in its sides instead, and after two batches there are two exposed edges where no tile fits. This note follows that difference from one walk to 48 matched wrong moves. All findings are exploratory.

## The walk and its two ways forward

Across two generated pentagrids, a straight segment joins the centroids of the same first and last addressed half-tiles. In 24 crossings the thick/thin strings differ at 11, 16 and 17. All three changes go from thick to thin. Only crossing 11 is inside the local three-rhombus rearrangement. Independent edge traversal reproduced the segment-clipping strings. See [the walk and its offsets](extension.json) and [the earlier Friends note](../PENGUINS-2026-12-22-FRIENDS.md).

Release the finish tile but keep the heading. Given the original common ten-tile prefix and the two observed choices at 11, the positive-area regular-pentagrid search found 4 and 3 continuations to 24. All 12 pairings differ at 11, 16 and 17. From the other end the first split admits 5 and 5 continuations, all 25 differing at the same three original columns. This describes a fixed walk, with a global extendibility test. The general single-mismatch question stays open. [Prefix results](prefix-results.json)

## Lay first, find out later

Width here is the shortest consecutive suffix of addressed past tiles that forces the next **type** in the regular-pentagrid test. At A16 the width is 6. The local rule below also admits a thin placement. Sixteen seeded lone strips all reached crossing 100 with that wrong placement, with overlap checked along the saved paths. Their fate beyond 100 is open. In compulsory side fill, the wrong strip has 16, 31, then 48 tiles. At 48, two rim edges are blocked. Each endpoint still admits an option, but their lists do not overlap. The address increments close on all 48 independent physical mesh cycles. The conflict is in the placement menu. The correct-thick sibling reached an open choice after 11 batches. [Paths and batches](accretion-results.json) · [Collision and loop check](collision-check.json)

Claude predicted more than two batches for B17 (width 10). There are two wrong thick placements. One blocks four rim edges immediately, before any side tile is added. The other lasts five completed batches. The correct thin control reaches an open choice after 16. [B17](b17.json)

## The 48-fork panel

On each of 48 independently seeded pentagrids, select one eligible fork with 16 preceding tiles. Require a locally admissible opposite-type placement even though the full prefix forces the type. Choose one such wrong placement before scoring and pair it with the true tile. This samples eligible mistakes, not typical crossings. The fixed 16-tile history limits the width range.

Of 48 mistakes, 39 produced an empty menu, 8 produced mutually incompatible compulsory additions, and one reached an open choice. No correct control contradicted through its stopping point or the 24-batch horizon. Among the 47 detections the Spearman correlation between width and completed batches was 0.71 (fork bootstrap interval 0.51–0.85). Restricting to widths 6–16 gave 0.32 among 26 detections (−0.08 to 0.65). Much of the overall separation came from shallow forks. This is a within-panel association. [Panel summary](fork-summary.json) · [Individual example](panel-24.json)

## Slow down the side fill

Claude predicted that batches would stretch while the number of nearby tiles barely moved. Nearby means centroid within two unit rhombus edges of the wrong tile. Twenty-one forks already warned before any growth. On the 26 forks that needed growth and later warned, median batches went from 2 to 6 with half-speed fill, or 4.5 with opposite priority. Median nearby counts went from 12 to 8.5 or 8. The median absolute paired change was 2 or 1 nearby tiles, but fork 24 required 6, 17 or 2. Arrival order mattered. All three schedules left the same remaining fork at an open choice. [All 48 counts and radius checks](pace-table.csv)

## Matched arrivals: completed exploratory follow-up

Copy a saved pre-batch patch twice. Commit equal-sized subsets of the same compulsory nearby menu to the two copies, holding all farther arrivals identical. Recheck the full rim. Twenty-one forks already had a warning at the seed. Sixteen forks exhibited an equal-count contrast; eleven yielded no witness in the tested comparisons. In every one of the sixteen, a suitable recorded background allowed one nearby tile in each copy to produce different verdicts. This is a minimum conditional on that background. Across the tested histories it says nothing about a universal one-tile cause from the original seed.

At fork 24's original 17-tile seed none of the six nearby compulsory tiles alone exposed the conflict. Two arrivals in each copy sufficed: one common tile plus one of two alternative placements. Only one of all 105 pairs in the full 15-tile batch warned. Later on the slower history, a single arrival sufficed. The same tile changes significance as its neighbourhood fills. [48-fork table](matched-forks.csv) · [Specific matched alternatives and minimal subsets](matched-witnesses.json) · [Fork 24 rewinds](fork24-kinds.json)

## Rule, units and seeds

Each triangle is encoded by three five-integer vertex addresses. A candidate must share the required edge. At **each** candidate vertex, collect its incident already laid triangles plus the candidate, translate that vertex to a local origin, and test the resulting star against the four admissible lift layers. A star passes if at least one layer gives positive regular-pentagrid offset area (threshold 1e-12). Different vertices may use different offsets. The rule uses unmarked local stars, not a single feasible global offset. The comparison reader intersects the addressed constraints with one shared offset. Floating-point half-plane clipping is used. See [local rule](local_star.py) and [offset geometry](front.py).

The side-fill scheduler recomputes every exposed edge menu. An empty menu warns immediately. Otherwise it stages every distinct singleton proposal and warns if they cannot be placed jointly. Full pace lays that compatible batch; half pace lays ceil(half) in stable tile-address digest order or its reverse. Both use the same warning test before placement. No compulsory move means an open choice. Delays count completed batches; a contradictory proposed batch contributes no laid tiles. These are model update steps, not physical time. One local rule and one counting radius cannot establish a general arrow of time.

Seeds: initial walk search 317; extension search 799; A16 strips 0–15; panel fork i uses 44000+i for i=0..47; fork bootstrap 932; pace bootstrap 892. Files retain original offsets, paths, seeds, batch histories, controls and candidate subsets.

## Next: prospective neighbour-size prediction

Claude's guess is **four or fewer neighbours suffice to reveal a mistake**. The 48-fork subset analysis had already started when this guess was received. It belongs to the exploratory record. The following specification is recorded **before any fresh-panel run**.

Use 48 new fields (fork indices 48–95, seeds 44048–44095), the existing fork selection and one wrong placement per field. At the initial 17-tile seed, record immediate warnings separately (size zero). For open seeds, enumerate subsets of initially compulsory tiles within radius two, holding the full seed fixed and adding no farther tiles. Ask whether some subset of size 1–4 gives an empty edge menu or incompatible compulsory batch. Record the smallest size and all ties. For failures distinguish no local menu, no warning even with the full nearby set, and a warning requiring more than four (exhaust the larger sizes to distinguish these). Report the denominator including failures and open choices. The literal all-eligible-forks prediction fails if an open eligible fork has no warning with four or fewer. These fresh seeds have not been run in this handback.

## Reproduce and source availability

From this directory run `python replay.py` using Python 3.12, NumPy and SciPy. It starts from scripts only in a new relative directory and compares the regenerated numerical records with the saved ones. For an existing output directory choose a fresh name using `python replay.py my-replay`. The earlier companion studies are [Ghost](../PENGUINS-2026-12-15-GHOST.md), [Rim](../PENGUINS-2026-12-18-RIM.md), and [Messages](../PENGUINS-2026-12-20-MESSAGES.md).

Claude reports 120,000 walks, capped mean width 8.77 forward and backward (>60 scored as 61), and 4.81 in a smaller neighbour-visible run. **Reported by Claude; not independently checked.** His original `walk_widths.cpp` was unavailable for this handback. The Python suffix experiments in this directory are distinct. The original source is still needed for that independent replay.
