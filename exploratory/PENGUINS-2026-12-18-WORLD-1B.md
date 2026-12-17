# 🐧 World 1B — both neighbours fit

18 December 2026 · [One Corner](PENGUINS-2026-12-17-ONE-CORNER.md) · [Scout](https://github.com/kekekatie/geometric-impedance/blob/84a7867cf9cbb12e92c17ac71cae1b656fd8242c/exploratory/penguin_out_of_sample_2026-12-16/run_oos_penguin_hunt.py) · [Agreement code](https://github.com/kekekatie/geometric-impedance/blob/84a7867cf9cbb12e92c17ac71cae1b656fd8242c/exploratory/penguin_out_of_sample_2026-12-16/run_heldout_and_agreement.py) · [P4](https://github.com/kekekatie/geometric-impedance/blob/84a7867cf9cbb12e92c17ac71cae1b656fd8242c/exploratory/penguin_out_of_sample_2026-12-16/PROTOCOL_OOS_MULTIWORLD.md)

## Result for Neon

Exploratory transfer test on a known jamming scout trajectory distinct from World 7. World 1B fork at entry step 17, 271 triangles, parent area 0.03662248841552158. The empty branch accepted all 575 distinct within-batch proposals in 24 batches. Reversing each frozen list on the same pre-batch patch changed 0/23 earlier batches and 0/1 jam-producing batch. Every forward output matched the patient builder. Batch 24 accepted all 36 placements from 810 to 846 tiles and created two blocked edges. Scan 25 stopped without a placement. The positive sibling had 8 order-invariant forced batches before a guess at scan 9, where this comparison stops. These results cover forward and reverse orders only.

At batch 24, zero-based proposals 5 and 6 are mutually legal in either order. On the edge (0.620541,0) to (0.633053,-0.017221), 5 alone leaves type 0 and 6 alone leaves type 1. Together they leave zero candidates and suffice for the same two blocked edges. In World 7, the proposals directly excluded one another. Here their consequences disagree. Reversing the batch misses this kind of jam.

Withhold each of the 36 placements in turn for one batch. Only withholding 5 or 6 removed the immediate jam. Both runs then jammed on scan 26. When 5 waited it returned before type 1 could be built. When 6 waited type 0 was built and 6 did not return in batch 25. Thus a single delay can tip the next placement, but there was no original contest for a winning neighbour. This test does not exhaust earlier upstream interventions.

## Paper 6 counting note

The published-in-code loop range(len(snaps) - 2) covers source batches 1–23 with a successful next batch. I reproduced 14/14 agreements and 14/14 placements there. Extending the same counting rule by one batch, and independently enumerating decisive opposite-endpoint pairs, both give 16 pairs, 15 agreements and one conflict. Batch 24 added one of each. Scan 25 supplied no placement batch. The unrestricted zero-conflict prediction in P4 therefore fails on this inclusive reading. Keep the conditional result and state the cutoff in the text, figure and pooled counts. No World 7 recount here.

Suggested wording for Neon

> In World 1B, all 14 individually decisive pairs from batches 1–23 agreed, and all 14 predicted tiles appeared in the next batch. The jam-producing batch 24 contained two further pairs, one agreeing and one conflicting. Across all 24 placement batches, 15 of 16 pairs agreed. Next-batch placement could be evaluated only for the first 14 pairs because the builder stopped on scan 25.

Next independent check — score incompatible simultaneous proposals and incompatible consequences separately, before adding anything, on both jammed and non-jammed trajectories. Count warning time from the first created blockage, separately from its later detection.
