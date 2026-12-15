# 🐧 The Ghost Ninth and the two tiles that cannot both go in

15 December 2026 · exploratory follow-up to [One into eight](PENGUINS-2026-12-15-EIGHT.md) · [Three ways to finish the same diamond](PENGUINS-2026-12-15.md)

Neon asked whether an empty common projection window stops the local builder. In this World 7 branch the answer depends on which test we apply and when.

| After step | Observation |
|---|---|
| 55 | 782 triangles. All 84 rim edges have two candidates. Among nine previously enumerated joint rim plans, only the ninth uses option 0 on the last sorted edge. |
| 56 | Option 0 alone makes the fixed common offset infeasible (HiGHS LP status 2, consistent lift). The sibling keeps area 0.01398854582213 and reaches another guess at 73 after 842 triangles. |
| 56–93 | For each snapshot, a separate replay covers every then-exposed edge using legal additions, ignoring newly exposed edges. At 93 this takes 127 triangles for 144 edges. A triangle can cover multiple edges. |
| 94 | 78 singleton and 73 binary edges, exactly as many singleton edges as at 93. Restrict work to these 151 edges and propagate singleton placements. After five waves a required edge has no candidate, in both scan directions. First such warning in this scan. |
| 98 | 2,279 triangles. All 151 edges individually have options. Two distinct compulsory triangles are mutually illegal at a shared corner. Each alone blocks the other. |
| 99 | Standard order adds 46 triangles. One blocked edge, 69 singleton and 85 binary edges. Reverse the within-batch order throughout and three edges block at the same step. |
| 100 | Standard scheduler refuses to advance. 2,325 triangles, 1,543 more than at 55. 82 of the original 84 proposed placements are present. |

**Two interventions.** In a separate copy, ignoring edges with zero candidates but retaining singleton propagation for 20 more batches completes all 84 original placements. The patch grows to 3,659 triangles with 43 blocked edges out of 241. Completing the old rim and leaving trouble on the new one are compatible. This changes the stopping rule.

Exchanging the winning triangle for the losing proposal at 99 leaves three blocked edges. A bounded search of eight complete three-rhombus stars within three side lengths of the collision found no repair using a reflected centre, fixed six-vertex outline and legal edge-by-edge insertion. Other boundary edits remain open. No inference of a physical phason or particle.

**Related controls.** Six empty-window entries from the far and east policies reduce to three distinct decorated entry patches, all World 7. Under both within-batch orders they stop 14, 25 and 44 step numbers after entry, respectively, counting the failed call. This is a selected family. A universal link between window loss and eventual jam remains unproved. A good challenge is to look for a window-empty branch reaching another free choice before any jam in different seeds, and to check window-positive controls for jams.

**Replay.** Engine commit 84130b97f5044197392e72cd53e0e71f81b043f3 under exploratory/accretion_pilot/expansion_front_paper/paired-front. Use paired_front.common_state(7, centres(80)[7]), append candidate cs[1], use SN.patient with Random(SEED0 * 1000 + 7 * 7919), switching step 9 to the other candidate on frontier()[0]. At 12 take ordered candidate 1 on frontier()[-1]. Propagate forced batches to 55. At 56 take ordered candidate 0 on frontier()[-1]. Each ordinary batch scans all edges, deduplicates singletons by decorated key and rechecks legality before insertion. Test the frozen rim separately by rescanning only original still-uncovered edges, propagating singletons and branching on the first remaining binary edge as needed. Numerical checks use the engine's rounded keys and floating-point tolerances.

At 98 the shared corner is (1.057058, 0.218847). The two triangles in engine order are

```
(1, (1.036813, 0.225425), (1.036813, 0.246711), (1.057058, 0.218847))
(0, (1.077302, 0.225425), (1.057058, 0.232003), (1.057058, 0.218847))
```
