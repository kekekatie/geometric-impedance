# 🐧 The mirror walk

21 December 2026 · Katie and Astra · exploratory follow-up to [Four steps](PENGUINS-2026-12-21-FOUR-STEPS.md)

## What changed

Test each unordered pair of shared decorated triangle centres inside the previous radius .24 disk, including short walks and sites without a shared surrounding layer. Repeat with one seeded interior point per shared tile, held fixed across both fields. Classify by minimum shared edge-neighbour depth (0, 1, or at least 2) and length below or above the previous .12 threshold. Keep complete straight traversals. The C++ walker rejects a line within .000002 of a vertex of any crossed triangle, even if just beyond an endpoint. This clearance convention differs from the previous segment filter. Counts cover these finite point sets only.

| Offset pairs | Endpoints | Retained walks | Single exchanges | Blind exchanges |
|---|---|---:|---:|---:|
| 0–11 | Centre | 1,476,818 | 237,940 | 18 |
| 12–23 | Centre | 1,246,592 | 149,675 | 15 |
| 0–11 | Interior | 1,550,881 | 246,105 | 29 |
| 12–23 | Interior | 1,311,889 | 154,280 | 30 |

Every blind single exchange had separation four. All 92 occurred below .12 with minimum shared depth zero. Both previous endpoint and length filters would separately have excluded these examples. Paths share tiles and offsets, and repeats are correlated. No general exclusion theorem follows.

## Geometry and reading

All 33 centre cases read 1011111 versus 1111101 up to swapping worlds. In the first 18, tracing the reflected reversed strip agreed to tolerance. The 33 full centre pairs match after ordering by type word and aligning translation, rotation and handedness (max coordinate spread below 1.5e−12). The 59 interior cases include longer words. All 92 share the same five-tile paired geometry between mismatches (max spread below 2.2e−12 with ordered vertices and rigid alignment). This is numerical congruence. We regenerated all hits with 12-decimal coordinates and independently clipped segments. The larger search uses six-decimal vertices. The plot uses a rigidly aligned example with type 0 gold.

The five-state rule maps type 1 around 0 → 1 → 3 → 2 → 0 and fixes 4. Four consecutive 1s act as the identity. Thus 01111 and 11110 induce the same transformation from every starting state. No common continuation can recover a distinction from this dial alone. The earlier reversible three-state table (1,1,0,2,2,0), tested after discovery, distinguishes both seven-tile words from all three starts. Neither result implies a natural particle, force, or time frequency.

Extending each of the first 18 lines by one original length at both ends distinguished 16 final readings from initial state 0. Inputs beyond the original strip can differ. This is not recovery of a lost state. Next test the same five-step core during incremental growth, separating arrival order from spatial crossing order.

## Replay

Extract FourStepsStudy.zip and nested dependencies as for its pentagrid replay. Use Linux with g++ and Python. In a clean working directory run these commands in order.

```sh
export OPENBLAS_NUM_THREADS=1
python newworld.py
g++ -std=c++17 -O3 hunt.cpp -o hunt
python hunt.py
python repeat.py
python totalsread.py
python motifs.py
python confirm.py
python verifyall.py
python reader.py
python mirrorpic.py
```

The sites files index sorted triangles. The totals files record minimum depth, long flag, separation (zero denotes all retained walks), count. Cases files retain every blind exchange and up to ten others per bin. The coarse motif grouping in motifs.py is diagnostic only. Use verifyall.py for the fine comparison. Rendering needs Pillow and the indicated Lato Bold path.
