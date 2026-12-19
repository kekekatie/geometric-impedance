# 🐧 Can the Weave recover the Address?

20 December 2026 · Exploratory follow-up to [Rim sufficiency](PENGUINS-2026-12-18-RIM.md) and [Neon's independent audit](https://github.com/kekekatie/geometric-impedance/blob/fffb3cba22339643ba35f37af755d463f8ac6261/exploratory/penguin_out_of_sample_2026-12-16/RIM_PROOF_AUDIT.md).

## Test and result

World 1B, the 270-triangle fork parent, its compatible child, then 12 geometric layers in each of two regular completions. These 26 related positive snapshots all have one connected boundary cycle. The growth paths use complete reference tilings to generate inputs. The reader receives only the boundary data. This does not show the same result for disconnected contours, holes, inconsistent histories or local readers with a bounded viewing radius.

The decorated reader uses one triangle owning each exposed edge, deduplicated. Inputs are anonymous shared vertex IDs, ordered triangle roles, shape and directed leg headings relative to the first leg of a shuffled seed. No absolute position, grid axes, interior tiles, supplied higher-dimensional labels or construction times. It takes the first A to B leg as positive axis zero, sets its A address to (2,0,0,0,0) and adds signed unit vectors along legs. Directions in steps of 36 degrees give axis 3m modulo 5 and sign (-1)^m. Loops must close. The ordered roles fix layers (2,3,1) or (3,2,4). This is a relative reconstruction up to coordinate convention, including possible layer reversal. The verifier aligns the independently lifted full patch to that frame only to score it.

All 2,760 rim vertex observations matched in that frame. All 26 exact sets of active window inequalities matched. Repeating with a reflected frame and another seed also passed on all patches. These are finite checks of the fixed-lift result together with a connected rim reconstruction. The propagation proof for addresses is simply path addition on a connected graph when a consistent lift exists. Conserving the whole polygon also relies on the earlier rim argument.

## Replaying candidate decisions

For each of 2,041 exposed edge observations, the harness uses the owning triangle and edge geometry to list candidates using the engine with that triangle alone. It checks the list contains every full local option. The reader tests each candidate against the rim window and shared addresses. The full comparator uses all tiles and full addresses. Both use the same exact clipping and decoration predicate. There were 3,216 candidate-edge observations, 2,278 passed the full local rules, 2,135 retained strict ideal feasibility. Every feasible candidate was locally legal. No disagreements on the 3,216 binary tests. 143 locally legal options were excluded, including the original purple option. 94 edges retained two possibilities. These are individual tests, not a count of independent simultaneous choices. This reproduces ideal decisions, not the entire local scheduler or its order. The edge proposals use physical geometry. The window reader itself uses only the anonymous records. Input directions and vertex matching are discretized from engine floats, while window comparisons use Q(sqrt(5)).

## How little can we give the reader?

The second reader sees only a closed walk of directed boundary segments in units of one tile side, rotated to start at heading zero. A unit step lifts to a signed basis vector. A short or long diagonal lifts to a signed sum of two basis vectors of the same sign. The first implementation used differences for diagonals and failed decoding. The corrected rule follows the actual low-to-high subdivision. The walk closes in all 26 cases. Enumerate possible layer shifts and retain those with a positive vertex-window intersection. Exactly one survives per patch in the chosen frame. The full layer sequence matches up to reversal. The starting absolute address remains a convention.

* Using only the vertex pentagons, 17/26 windows match. The nine others overestimate ideal freedom. Exact area equality suffices here because the full window is contained in the vertex window after frame alignment and both have interior.
* Enforcing the whole diamond implied by each exposed diagonal as well gives 20/26. This is a stronger use of the same contour. No impossibility theorem about extracting more from the outline follows.
* Starting from the vertex test, six of the nine misses need one additional rim diamond, one needs two, and two need three. These minima use the full answer to select missing facets and solve a set cover. They show sufficiency in hindsight, not how a blind reader would select the cheapest witnesses.

In B6 the full 587 triangles and the 50 exposed-edge owners give exactly the same polygon. The vertex test alone gives 2 + sqrt(5) times its area. Four different single rim diamonds can each repair it. The diagonal test also succeeds here. In the picture gold indicates one such owner. The purple region shows excess offset area, not a probability, number of futures or extra physical area.

## Suggested audit

Rebuild the lift from turns and lengths with no frame information. Try the six remaining contour mismatches. Can the same outline occur with two different ideal face windows, or can the contour imply the missing constraints? Test new geometries. Keep rim-only decision recovery distinct from local access to the entire rim. Do not assume independent layer normalisations locate disconnected components relative to one another.
