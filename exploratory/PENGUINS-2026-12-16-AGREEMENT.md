# 🐧 When two sides agree

16 December 2026 · [Eight consecutive edges](PENGUINS-2026-12-16-EIGHT-EDGES.md) · World 7 · exploratory

0 and 1 label tile types. Either a same or an opposite constraint cuts four possible pairs down to two. The eight-edge strip has three opposite joins. Its two complete strings are 01111001 and 10000110.

## Controlled strip

Start at advances (2,2) and insert an option at each end. With only the eight edges active, 01 and 10 each finish in three forced batches. 00 and 11 each conflict in the middle. Starting from either compatible end alone completes the identical decorated strip in seven batches. This is a comparison of final arrangements, with construction order removed. In unrestricted whole-patch propagation, all four hand-seeded pairs give an outside blockage after one batch. Only by skipping blocked edges do the compatible strips finish there. Local completion says nothing by itself about global extendability.

## Agreement in recorded growth

Scan steps 63–98 inclusive of eight related delay histories. On a two-option frontier edge, look for two actual placements from the following batch, each touching a different endpoint and leaving exactly one candidate when tested alone. Check both additions and the full batch with the original decorated candidate routine. This search specifically selects already individually decisive contributions. It excludes one-sided and jointly necessary constraints.

There are 310 occurrences across 49 distinct edges, each with one observed neighbour pair. In every occurrence the two neighbours leave the same decorated choice. Omit either neighbour from the batch and the other preserves the result. Omit both and both options return. This is a one-step counterfactual with the remaining batch fixed. The actual builder placed the survivor in the next batch in 310/310 cases. Both tile types can become compulsory. Of 49 edges, 20 settled on type 0, 29 on type 1. At 46 edges the two neighbours were of different types.

Insert just the survivor after the deciding batch and inspect newly exposed edges. Across occurrences 249 placements expose one edge and 61 expose two. All 371 newly exposed edges immediately have one candidate. This counts exposures, not independent options or distinct geographical sites. The histories overlap. No claims about general frequencies, broader stability, or physics follow.

Next test: for an unchanged local result, compare what the two different supporting neighbours do to other edges later in growth. A local backup may have distinct effects elsewhere.
