# 🐧 How many choices are on the rim?

15 December 2026 · World 7 · Exploratory follow-up to [Three ways to finish the same diamond](PENGUINS-2026-12-15.md)

At step 11 of the alternate B path, 226 triangles expose 52 edges with two legal decorated candidates each. We freeze this rim, ask for one of its two original candidates per edge, and require mutual compatibility. **Five complete assignments survive.** These are static fillings. The patient scheduler can leave edges untouched for many rounds and can expose new choices elsewhere.

## From 52 to five

We checked all 1,326 unordered edge pairs, testing all four combinations in both insertion orders.

* 1,275 pairs allow all four combinations in isolation.
* 49 pairs require equal or opposite local indices. These links form three chains of 19, 19 and 14 edges. Fixing one candidate anywhere in a chain fixes its entire pattern conditional on filling the rim.
* The remaining two pairs each disallow one combination. With the first edge of each chain as representative, setting C to 1 requires both A and B to be 1.

A bit is the candidate index at the representative edge. These labels depend on the ordering convention. Of eight chain settings, 000, 010, 100, 110 and 111 pass. All five built successfully in forward and reverse edge orders. The three rejected settings violate the pair constraints. This test requires every chosen pair to be compatible as well as the complete assignment to build.

The five positive-area offset regions lie within the parent region by construction. Their combined area is 0.05061103423765125 versus 0.05061103423765195 for the parent. Maximum pairwise intersection area is below 2e-16. Coverage is numerical up to area tolerance. No assertion about individual boundary offsets, equal probabilities, arbitrary future extendibility or other worlds follows.

## The lifetime of an option

Separately, track exact decorated candidate keys at round boundaries in six free-edge policies, 29 related paths, steps 11–60. Exclude 3,016 candidate-path records already optional at 11 from the new-entry counts. Among 7,068 later entries, 2,172 became forced, 2,219 disappeared unplaced, 47 were selected directly and 2,630 were still open at cutoff. The longest observed interval ending in resolution was 43 rounds. No unplaced disappearance was followed by a return of that same key within these traces. A missing candidate is not necessarily geometrically forbidden forever.

Across both cohorts, 3,013 two-option edges narrowed to one without direct selection. For each, replay the preceding full patch and test individual arrivals and omissions within the deciding batch. In 2,839 cases one incident triangle sufficed and omitting it restored both options. In 174 cases two triangles each sufficed, and omitting both restored both options. This is a local menu diagnostic, without requiring ablated batches to be scheduler outputs. Counts repeat shared histories. The tiling only grows, so this measures unresolved options, not the decay of assembled objects.

## Replay the five fillings

Use Python 3.12 and NumPy with the [pinned paired-front engine](https://github.com/kekekatie/geometric-impedance/tree/84130b97f5044197392e72cd53e0e71f81b043f3/exploratory/accretion_pilot/expansion_front_paper/paired-front) on PYTHONPATH in a fresh directory. The following writes layout.json. The companion FiveWindows.zip contains the separate lifetime audit and figure.

<details>
<summary>Python code for the fixed rim</summary>

```python
import csv, pickle, random, multiprocessing as mp
from collections import Counter, defaultdict
import paired_front as P
from paired_front import E, L, D, S, SN
Sl = SN.Sl

def start():
    base, e, m, cs, meta = P.common_state(7, P.centres(80)[7])
    q = L.Patch(base + [cs[1]])
    r = random.Random(P.SEED0 * 1000 + 7 * 7919)
    for step in range(1, 12):
        prev = L.Patch(q.tris)
        status, n, kind = SN.patient(q, r)
        if step == 9:
            opts = SN.ordered(D.candidates(prev, *prev.frontier()[0][:3]))
            alt, = [t for t in opts if E.tile_id(t) != E.tile_id(q.tris[-1])]
            q = prev
            q.add(alt)
        else:
            assert kind == 'forced'
    assert len(q.tris) == 226
    return (q, Sl.rank_of(base))
import itertools
q, rank = start()
base = q.tris
F = q.frontier()
C = [SN.ordered(D.candidates(q, *e[:3])) for e in F]
assert len(F) == 52 and all((len(z) == 2 for z in C))
A = [[L.Patch(base + [t]) for t in z] for z in C]
G = defaultdict(list)
pairs = Counter()
extra = []
for i, j in itertools.combinations(range(52), 2):
    mat = ''.join((str(int(A[i][a].legal(C[j][b]))) for a, b in itertools.product(range(2), repeat=2)))
    assert mat == ''.join((str(int(A[j][b].legal(C[i][a]))) for a, b in itertools.product(range(2), repeat=2)))
    pairs[mat] += 1
    if mat in ('1001', '0110'):
        G[i].append((j, int(mat == '0110')))
        G[j].append((i, int(mat == '0110')))
    elif mat != '1111':
        extra.append((i, j, mat))
print(pairs, G[0])
seen = {}
cc = []
for i in range(52):
    if i in seen:
        continue
    seen[i] = 0
    s = [i]
    for x in s:
        for y, d in G[x]:
            if y not in seen:
                seen[y] = seen[x] ^ d
                s.append(y)
            assert seen[y] == seen[x] ^ d
    cc.append(s)
print(len(cc), cc, extra[:20])
assert len(cc) == 3 and all((z == '1110' for i, j, z in extra))
valid = []
for bits in itertools.product(range(2), repeat=3):
    vec = {i: b ^ seen[i] for b, Ss in zip(bits, cc) for i in Ss}
    blocked = [(i, j) for i, j, _ in extra if vec[i] == vec[j] == 1]
    h = L.Patch(base)
    failed = []
    for i in range(52):
        t = C[i][vec[i]]
        if not h.legal(t):
            failed.append(i)
        else:
            h.add(t)
    assert bool(failed) == bool(blocked)
    if not failed:
        valid.append(vec)
        print(bits, blocked, failed, Sl.area(Sl.region(Sl.constraints(h.tris, rank))))
    else:
        print(bits, blocked, failed)
print('valid', len(valid))
regions = []
for v in valid:
    ts = [C[i][v[i]] for i in range(52)]
    h = L.Patch(base)
    for t in reversed(ts):
        assert h.legal(t)
        h.add(t)
    K, pos, conf = Sl.M.lift(h.tris)
    assert not conf
    regions.append(Sl.constraints(h.tris, rank))
area = lambda *z: Sl.area(Sl.region(*z))
assert len(valid) == 5
assert abs(sum(map(area, regions)) - area(Sl.constraints(base, rank))) < 1e-09
assert max((area(a, b) for a, b in itertools.combinations(regions, 2))) < 1e-09
print('regions', area(Sl.constraints(base, rank)), sum(map(area, regions)), max((area(a, b) for a, b in itertools.combinations(regions, 2))))
print('groups', [(min(s), len(s), Counter(((C[i][seen[i]][0], C[i][1 - seen[i]][0]) for i in s))) for s in cc])
import json
print('poly', [len(Sl.region(c)) for c in regions])
print('dist', Counter(((len(G[i]), len(set(map(L.key, F[i][:2])) & set(map(L.key, F[j][:2])))) for i in G for j, d in G[i])))
assert len(set((D.dkey(t) for z in C for t in z))) == 104
print('fringe', [(i, j, len(set(map(L.key, F[i][:2])) & set(map(L.key, F[j][:2])))) for i, j, _ in extra])
with open('layout.json', 'w') as f:
    json.dump(dict(base=[list(D.dkey(t)[1:]) for t in base], edges=[list(map(L.key, e[:2])) for e in F], groups=cc, regions=[Sl.region(c) for c in regions], bits=[[v[s[0]] for s in cc] for v in valid], vectors=valid, area=[area(c) / area(Sl.constraints(base, rank)) for c in regions], extra=extra), f)

```

</details>
