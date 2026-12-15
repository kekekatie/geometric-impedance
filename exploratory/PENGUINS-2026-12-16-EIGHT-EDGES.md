# 🐧 Why the stripes cross · eight consecutive edges

16 December 2026 · [Following the purple](PENGUINS-2026-12-15-PURPLE.md) · World 7

The 64 edited step-98 starts give a local explanation of the two diagonals. This is a retrospective analysis of one fork in one batch convention. We located eight consecutive boundary edges from the odd-difference collisions, ordered from smaller to larger x. Match edges by unordered rounded endpoints. At A=B=2 all eight are exposed and each has two decorated candidates. In some earlier configurations the last two edges are still being built.

## Local check

Label the options by triangle type 0 and 1. Test the four possible pairs across each of the seven joins by inserting each candidate and checking the other in both orders. The permitted relations are opposite, same, same, same, opposite, same, opposite. In the (4,2) and (2,4) starts, propagating only the singleton on the strip gives 01111001 from the left and 10000110 from the right, both written in left-to-right order. These assignments disagree at every position. Other construction can be suppressed in this local check.

## Derivation conditional on the observed entry schedule

With one-based positions j=1…8, advances a,b from 0 to 7, and no opposing front, the first forced positions start at step labels 102−a and 102−b. This phase offset is calibrated from the patch. Each forced placement leaves the next edge with one choice in the next batch. The two extrapolated arrival labels at position j are

- Left 102−a+(j−1)
- Right 102−b+(8−j)

Their intersection gives position 4.5+(a−b)/2 and step 105.5−(a+b)/2. The first blocked step is the ceiling of that step, equivalently 106−ceil((a+b)/2). An integer position loses both options together. A half-integer position means adjacent compulsory proposals conflict, with blockage in the next batch. Ordinary order blocks the higher position and reversed order the lower in this patch. Additional off-strip blockages can accompany either result.

## Check and decoding

Both orders matched the status sequence at every selected edge in 336 snapshots each, including the final collision. The simulator continued past northern jams to the first southern one. These are correlated checks on the discovery family. Only the selected eight edges are decoded. Recording the step T and one-based blocked indices U (usual), R (reverse), recover the signed difference as U+R−9. The sum is 2(106−T)−1 if U=R, otherwise 2(106−T). Half the sum plus or minus half the difference restores a and b. All 64 input pairs round-trip.

Open question: does another fork supply the same type of strip and entry speed? We have not derived the entry delay from arbitrary seed geometry or established a rule for other schedulers.
