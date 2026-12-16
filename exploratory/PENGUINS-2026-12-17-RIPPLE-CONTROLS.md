# 🐧 Which neighbours carry the ripple?

17 December 2026 · [Previous ripple study](PENGUINS-2026-12-17-RIPPLE.md) · World 7 · exploratory

## Matched delays

For each of the 49 earlier interventions, take a different pair from the same recorded history and batch, excluding every recorded Agreement pair there. Match unordered tile types and shared vertex count, forbid either original tile and reuse of the same pair in that batch, then greedily minimize centroid spacing discrepancy (rounded to 0.001 scale units, deterministic tile-key tie break). This excludes Agreement as originally defined on opposite endpoints of a two-option edge. Other kinds of shared responsibility are possible. The eight histories overlap.

Delay one neighbour in each copy and release both immediately. Compare decorated tile sets after each forced batch up to first equality or absolute step 99, before advancing through any blocked edge. Both initial neighbours returned in the first batch throughout. First-batch differences occurred in 49/49 Agreement vs 36/49 controls. The 12 pairs matched exactly at rounded spacing gave 12/12 vs 10/12. Whole patches matched by the cutoff in 45 vs 34. No inference of permanent disagreement.

Count differing batches actually observed. Agreement had more in 24 pairs, fewer in 23, tied in two. For maximum centroid distance to the nearer original neighbour, the split was 25 vs 24. Both measures favoured Agreement 8 vs 4 in the 12 spacing matches. Durations and reach are censored, with equal observation limits within pairs. No clear general advantage in range or duration.

## Where does the difference go?

Each differing output batch supplies a ranking task. Compare each differing newly scheduled reference tile with each unchanged scheduled tile in that batch, half credit for ties. Scores use the previous difference set. Physical and perpendicular distances use nearest triangle centroid (perpendicular uses mean projected vertices in the 2D lift without layer). Contact counts shared vertices with the best neighbour. Dependency tests whether removing any one previously differing tile from the intact previous arrangement removes all single-candidate routes forcing the proposed tile. This uses more information than a distance, and is a retrospective diagnostic. It does not test the full linked-chain graph.

| Within two physical scale units | Agreement | Control |
|---|---:|---:|
| Comparisons | 788 | 2,314 |
| Physical closeness | 84.0% | 89.5% |
| Perpendicular closeness | 66.2% | 61.0% |
| Contact | 83.5% | 86.6% |
| Single-tile dependency | 95.5% | 88.6% |

Using the entire batch, physical closeness scores 99.4% and 99.7%. All 437 Agreement and 2,363 control differing scheduled tile observations touch a previously differing tile, sometimes only at a vertex. The four extra placements below are outside the scheduled candidate set. Comparisons repeat sites, weight large batches more and are not independent. This measures short-range propagation given the previous difference, not advance prediction of the entire path or tests of motif recurrence in general.

## A race at step 99

Four controls (delay,row 0,2 / 0,3 / 0,26 / 2,0) produced one extra tile each at step 99, at just two positions. Neither tile appeared in its ordinary reference through step 110. Rebuilding the last batch from step 98 reproduced the exact outputs. One reference blocked edge disappeared and three others appeared in each affected copy. Removing just the extra tile did not restore the original blocked set.

In all four cases the extra tile was already on the original list of locally forced candidates. The original builder rechecks legality in sequence. Reversing only that batch in the unedited run placed the extra tile too. One ordinary winner that changed under reversal was missing from the delayed candidate list in each case. Under reversed order none of the eight delayed arms had an extra tile relative to its own reversed reference. This does not imply identical patches. Timing can change which candidate wins under the usual schedule. The particular winner depends on the order rule.

Next test — isolate the competing placements and test their compatibility and order under matched delays away from the first jam.
