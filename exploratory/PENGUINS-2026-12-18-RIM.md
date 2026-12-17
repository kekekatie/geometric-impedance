# 🐧 Two diamonds and the reach of the rim

18 December 2026 · [Two futures](PENGUINS-2026-12-18-TWO-FUTURES.md) · World 1B · Exploratory result and a computer-assisted argument for review

## What is being preserved?

Keep the entire open polygon of feasible regular pentagrid shifts in a fixed lift, including every side, rather than a single working offset. Each recorded diamond is a rhombus with its two axis indices and lower five-integer address. A half-rhombus implies its whole face. Retain the lift convention, position and layer. Two loose tile shapes would not suffice. We count face constraints, not bits, local placement memory or the cost of discovering the witnesses.

## How much and how far?

At the 270-triangle parent of the World 1B fork, 135 diamonds define a quadrilateral. Exactly two different minimum pairs suffice. Both pairs are on the boundary and the members of each pair are ten shared-edge hops apart. Adding the compatible 271st half-tile gives 136 face requirements and preserves both pairs and the polygon. The four actual faces from the parent are printed by distances1B.py.

For the rejected purple choice, start with the existing diamond incident on that edge at distance 0. Include every parent face up to a specified graph distance and use its original address. At 13 shared-edge hops, 94 faces still permit purple with positive area. At 14 hops, 106 faces already reproduce the entire parent window and exclude purple. At distances 7 through 13 the partial area is exactly phi times the full parent area. The part compatible with purple is phi^(-3) times the full parent area. This plateau is one nested example, not a scaling law.

Of the 135 faces, 20 individually contradict purple in this lift, eight at distance 14, nine at 15 and three at 16. Even the closed intersections for these pairs are empty. Thus the earlier two-face certificate was not unique. Counting shared corners as one hop instead gives a threshold of 8. With a straight-line cutoff centred on the prospective diamond, first rejection occurs near 11.629 edge lengths. These are access distances for this reader. They do not measure propagation time or a lower bound on every possible algorithm.

## A growing edge

From the same compatible 271 triangles we added all immediate neighbours in each of the two previously certified ideal completions for 12 layers. This is a controlled geometric growth test, separate from the patient scheduler. The initial state is shared, so there are 25 distinct snapshots in the two 13-row traces. Exact rational interior points verify the final patches and hence all their prefixes. The full rim alone, meaning the faces of triangles owning any exposed edge, reproduced the whole polygon in every snapshot, including both 1,010-triangle endpoints.

| Endpoint | Face requirements | Minimum anywhere | Minimum on rim | Kept by rolling update |
|---|---:|---:|---:|---:|
| A | 514 | 3 | 4 | 4 |
| B | 515 | 2 | 3 | 2 |

At each update, take only the previous retained set plus newly required faces and solve the cover again. The retained set reproduced the entire window at every layer. No more than four were retained in these runs. A's endpoint shows the difference between keeping the right answer and keeping the fewest records. The simulation uses the whole geometry for generating tiles, lifting, checking and identifying new faces. It is not an archive-free builder.

## A general small summary

Each face imposes six strict affine inequalities in A,B from the three other grid directions. Normalize each by the absolute value of its first nonzero slope. Across ten axis pairs there are only ten oriented normals. Changing the integer address only shifts the intercept. Keep the tightest intercept in each direction. This is at most ten scalar bounds for the exact open polygon, including under append-only updates. It is not ten fixed-precision bits. Selecting a face supplying each active side gives at most ten faces for a positive-area window. A side must be supplied by at least one face in any exact subcollection, since a finite union of different lines cannot cover a nontrivial side. This justifies the exact set-cover computation in pocket.py. Bounds can be dropped on addition if already implied. Deletion is a different problem.

## Why might the rim suffice? A finite proof for independent audit

Claim under review. For a nonempty finite patch of these decorated half-rhombi in a fixed consistent lift with a strictly feasible full face window, the face constraints at its exposed edges alone give the identical open window. This concerns the ideal pentagrid model. It assumes the patch is a subset of a regular completion. It cannot be used alone to certify an arbitrary already inconsistent patch.

1. Take a side of the full polygon, with its normalized inequality r. Some face F supplies it. The same line must be a side of F's own polygon because it contains the full polygon. A translated representative suffices for F. The grid pair i,j and lower layer 1 or 2 give 20 representatives. In each case the individual polygon has three sides. There are 60 cases.
2. For each oriented normal the finite test chooses one linear score of physical position, common to all its face cases. For each case it finds a corner of F with the following property. Every complete incident star at that corner whose own polygon has side r contains an edge-neighbour G with identical inequality r and strictly greater centre score. See rimdirs.py and Directions.txt. The direction can depend on the oriented normal. A single trial direction failed eight cases. The successful test intersects the allowed directions over every case for the same normal.
3. Why is a tested star available? The complete indexed stars from the previous atlas calculation exhaust regular completions, verified by exact area, disjoint interiors and the decorated angular checks. Consider regular shifts within the full polygon approaching its side. The finitely many stars at the selected corner cover these shifts. Their closed domains therefore cover the side in the limit. At least one meets it along a segment of positive length. Since that star includes F, its polygon lies on the required side of the line, so r is a facet of the star. If neighbouring stars outside the patch vary, only one such star is needed.
4. If F does not occur at an exposed edge, both halves are present, since a lone half exposes its diagonal. All four exterior edges are covered. The neighbour G from that full star must then already occur in the patch, at least as a half. This follows because the selected star occurs along a sequence of regular completions of the patch, and the tile across a covered edge is fixed. Its copy of r is again a side because it contains the full polygon. Repeat with the same score. Strict increase forbids cycles, so finiteness forces a rim supplier. Equivalently take the highest-scoring supplier at the outset.
5. Every side is therefore supplied on the rim. Their strict half-planes determine the full open polygon. No conclusion is drawn about a line or point from closed constraints or about the availability of the common coordinate frame from an isolated rim fragment.

Audit details. Translating integer labels by a vector of sum zero translates the parameter domain and preserves equality of inequalities, adjacency and score differences. The star check is on 64 indexed configurations from the prior certificate, with no claim of 64 independent experiments. The ten candidate scores project the doubled rhombus centre on a rotated direction and its negative using exact cosines and scaled sines. All sign tests after lift extraction use Q(sqrt(5)). The helper clipping box is checked for artificial contact. See the previous note and its de Bruijn reference for the regular-grid input. This proof and code have not been independently reviewed.

## What to test next

Can an unlabelled connected rim recover the needed relative addresses and layer normalisation without looking inside? Compare full-lift and rim-reconstructed candidate decisions. Keep disconnected rims and holes separate. A positive answer would address the gap between a small certificate and a locally available one.
