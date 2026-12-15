# 🐧 More now, more now · Do new edges bring new alternatives?

World 7 · Exploratory follow-up to [One into eight](PENGUINS-2026-12-15-EIGHT.md)

## Where to resume

Test when new local options actually subdivide the projection window. Start by independently rebuilding the transition from step 54 to 55 on the farthest-edge path. Then classify other forced steps as refinements, restrictions, unchanged partitions or loss of a common offset. Include a different starting geometry. Check whether inherited constraints predict the outcome before growth. Record exceptions and preserve cases with no common window. This is a suggested next investigation.

## A worked example

The first 44 rounds after the step-11 snapshot on the farthest-edge path beginning with candidate 1 add 556 triangles. All 52 original two-option edges are settled by step 55. The growing rim exposes 160 new two-option edges. Of these, 76 are themselves settled, leaving 84. All 160 appear in the 43 forced batches following the initial choice.

Two equal-area halves of one thick rhombus arrive at 54 and 55. One exposed edge can have a single required move, or two options. Count the latter. Count each distinct forced tile only once even if several edges demand it.

| Step | Two-option edges | Groups after compulsory placements | Compatible local fillings | Positive-area fillings |
|---|---:|---:|---:|---:|
| 53 | 82 | 5 | 12 | 8 |
| 54 | 82 | 5 | 12 | 8 |
| 55 | 84 | 5 | 9 | 8 |

At each snapshot take all forced tiles first, then fill the original two-option edges. The two new edges at step 55 join a chain that grows from 12 to 14. On their own they allow only opposite candidate indices. The eight positive-area assignments at 55 project one-to-one to the same choices on the earlier 82 edges. The symmetric area differences between corresponding offset regions are below 1e-9. This is a snapshot comparison, not a proof of indefinite extension.

## Growth across the family

Six free-edge policies, 29 related paths, steps 12–60. Deduplicate 1,421 round observations by the ordered pair of full before and after decorated tile sets at engine precision. The 591 transitions are still dependent. They include 559 forced and 32 free-choice batches. New two-option edges total 1,667, including 1,664 during forced batches. The heavily unequal exposure matters. A forced batch may place many triangles, while a free choice places one. There were 234 net increases, 254 decreases and 103 ties. Across distinct transitions, Pearson correlation between physical area added and newly exposed two-option edges was 0.65. For net change it was 0.25. The units of area are one thin triangle. A growth round is a scheduler step, not elapsed physical time.

For each transition we checked that every new two-option edge was previously absent, each retained two-option edge preserved its two candidates and each departing edge either became compulsory or was filled. Counts refer to local options. They do not measure new motif types, independent bits, biological evolution or expansion of spacetime.

## Reproduce in a clean directory

Use Python 3.12 and NumPy on Linux. Point PYTHONPATH at [paired-front in the pinned checkout](https://github.com/kekekatie/geometric-impedance/tree/84130b97f5044197392e72cd53e0e71f81b043f3/exploratory/accretion_pilot/expansion_front_paper/paired-front). Run the following as a script with assertions enabled. It writes paths.csv, rounds.csv and temporary local files. Route digits index SN.ordered choices and should be read as strings.

<details>
<summary>Replay and comparison code</summary>

```python
import itertools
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

def area(ts):
    return Sl.area(Sl.region(Sl.constraints(ts, rank)))

def choose(fr, mode):
    if mode == 'near':
        return fr[0]
    if mode == 'far':
        return fr[-1]
    return max(fr, key=lambda e: ((e[0] + e[1]) * dict(west=-1, east=1, north=-1j, south=1j)[mode]).real)

def explore(mode):
    states = {'': (L.Patch(base), [], None)}
    for step in range(12, 61):
        new = {}
        for a, (h, H, jam) in states.items():
            if jam:
                new[a] = (h, H, jam)
                continue
            n = len(h.tris)
            status, _, kind = SN.patient(h, random.Random(1))
            if kind == 'guess':
                old = L.Patch(h.tris[:n])
                f = choose(old.frontier(), mode)
                for j, t in enumerate(SN.ordered(D.candidates(old, *f[:3]))):
                    new[a + str(j)] = (L.Patch(old.tris + [t]), H + [[t]], None)
            else:
                new[a] = (h, H + [h.tris[n:]], step if status == 'JAM' else None)
        states = new
        if step % 10 == 0:
            print(mode, step, len(states), flush=True)
        if len(states) > 64:
            raise RuntimeError
    out = {a: (H, jam, area(h.tris)) for a, (h, H, jam) in states.items()}
    pickle.dump(out, open('family7-' + mode + '.pkl', 'wb'))
    print(mode, [(a, j, round(v, 7)) for a, (H, j, v) in out.items()], flush=True)
modes = ['near', 'far', 'east', 'west', 'north', 'south']

def read(q):
    out = defaultdict(list)
    for j, e in enumerate(q.frontier()):
        opts = D.candidates(q, *e[:3])
        assert opts
        for t in opts:
            out[D.dkey(t)].append((len(opts), tuple(sorted(map(L.key, e[:2])))))
    return dict(out)

def scan(m):
    cache = {}
    for a, (H, j, v) in pickle.load(open('family7-' + m + '.pkl', 'rb')).items():
        q = L.Patch(list(base))
        prev = ()
        for i, batch in enumerate([[]] + H, 11):
            for t in batch:
                q.add(t)
            if batch:
                prev += (tuple(map(D.dkey, batch)),)
            if prev not in cache:
                cache[prev] = read(q)
            yield (a, i, cache[prev], batch)

def worker(m):
    data = list(scan(m))
    pickle.dump(data, open('menus-' + m + '.pkl', 'wb'))
    print(m, len(data), flush=True)
import hashlib

def rim(M):
    d = defaultdict(set)
    for t, es in M.items():
        for n, e in es:
            d[e].add(t)
    assert all((len(d[e]) == n for es in M.values() for n, e in es))
    return d

def digest(keys):
    return hashlib.sha256(repr(sorted(((k[0], *(tuple((round(x * 1000000.0) for x in v)) for v in k[1:])) for k in keys))).encode()).hexdigest()

def census():
    result = []
    ids = set()
    summ = []
    for m in modes:
        for a, i, M, b in pickle.load(open('menus-' + m + '.pkl', 'rb')):
            if i == 11:
                keys = set()
                start = len(result)
                ever = set(M)
                opened = {}
            d = rim(M)
            o = {e for e in d if len(d[e]) == 2}
            if i > 11:
                t = set(map(D.dkey, b))
                assert len(t) == len(b)
                prev = digest(keys)
                keys |= t
                code = (prev, digest(keys))
                new = o - old
                lost = old - o
                hard = lost & before.keys() & d.keys()
                consumed = lost - d.keys()
                assert all((e not in before for e in new))
                assert all((d[e] == before[e] for e in o & old))
                assert all((len(before[e] & t) == 1 for e in consumed))
                assert all((len(before[e] & t) == 0 for e in hard))
                assert len(o) == len(old) + len(new) - len(lost)
                first = sum((1 for e in new if not d[e] & ever))
                own = Counter()
                for u in t:
                    v = u[1:]
                    for j in range(3):
                        own[tuple(sorted((v[j], v[j - 1])))] += 1
                assert all((own[e] == 1 for e in new))
                same = sum((1 for e in new for u in t if set(e) <= set(u[1:]) and u in prevM))
                assert same == len(new)
                thickness = sum((k[0] for k in t))
                actual = len(t) - thickness + thickness * L.TAU
                origin = Counter()
                for e in new:
                    k, = [u for u in t if set(e) <= set(u[1:])]
                    origin[min(prevM[k])[0]] += 1
                assert min((min(prevM[k])[0] for k in t)) == max((min(prevM[k])[0] for k in t))
                result.append([m, a, i, int(code not in ids), len(t), len(old), len(new), len(hard), len(consumed), len(o), len(o) - len(old), first, len(d), len(d) - len(o), thickness, actual, origin[1], origin[2]])
                ids.add(code)
            else:
                seed = o.copy()
            old = o
            before = d
            prevM = M
            ever.update(M)
            if i == 60:
                summ.append([m, a, len(keys), len(o), len(o & seed), len(o - seed), len(d), sum((r[6] for r in result[start:])), sum((r[7] + r[8] for r in result[start:]))])
    return (result, summ)
if __name__ == '__main__':
    base_patch, rank = start()
    base = base_patch.tris
    with mp.get_context('fork').Pool(6) as pool:
        pool.map(explore, modes)
        pool.map(worker, modes)
    R, Q = census()
    for fname, head, data in [('rounds', 'mode route step unique built start new hardened chosen end net entirely_new rim forced thick area forced_birth choice_birth', R), ('paths', 'mode route built open old_left replacement rim births settled', Q)]:
        with open(fname + '.csv', 'w') as f:
            w = csv.writer(f)
            w.writerow(head.split())
            w.writerows(data)
    import numpy as np
    for z in [R, [r for r in R if r[3]]]:
        x = np.array([r[4:] for r in z])
        print(len(x), x.sum(0), Counter(np.sign(x[:, 6])), np.corrcoef(x[:, [0, 2, 6]].T))
    u = [r for r in R if r[3]]
    for name, rr in [('all', u), ('forced', [r for r in u if r[8] == 0]), ('choice', [r for r in u if r[8]]), ('example', [r for r in R if r[:2] == ['far', '11'] and r[2] <= 55])]:
        print(name, len(rr), Counter((np.sign(r[10]) for r in rr)), [sum((r[k] for r in rr)) for k in [4, 6, 7, 8, 16, 17]], sum((r[6] > 0 for r in rr)))
        if name != 'choice':
            print(np.corrcoef([[r[k] for r in rr] for k in [15, 6, 10]]))
h0 = pickle.load(open('family7-far.pkl', 'rb'))['11'][0]
Q = [L.Patch(base + sum(h0[:i - 11], [])) for i in [53, 54, 55]]
O = [{e for e, z in rim(read(h)).items() if len(z) == 2} for h in Q]
assert O[0] == O[1] and O[1] < O[2] and (len(O[2] - O[1]) == 2)
snap = []
for step, h in enumerate(Q, 53):
    f = h.frontier()
    c = [SN.ordered(D.candidates(h, *e[:3])) for e in f]
    fixed = {D.dkey(z[0]): z[0] for z in c if len(z) == 1}
    c = [z for z in c if len(z) == 2]
    assert len(set((D.dkey(t) for z in c for t in z))) == 2 * len(c)
    p = L.Patch(h.tris + list(fixed.values()))
    bad = defaultdict(set)
    links = defaultdict(set)
    for i, z in enumerate(c):
        for b, t in enumerate(z):
            assert p.legal(t)
            temp = L.Patch(p.tris + [t])
            temp.tris = [t]
            for j in range(i + 1, len(c)):
                for k, u in enumerate(c[j]):
                    if not temp.legal(u):
                        bad[j, k].add((i, b))
    for i, j in itertools.combinations(range(len(c)), 2):
        good = {(b, k) for b, k in itertools.product(range(2), repeat=2) if (i, b) not in bad[j, k]}
        if good in [{(0, 0), (1, 1)}, {(1, 0), (0, 1)}]:
            links[i].add(j)
            links[j].add(i)
    seen = set()
    cc = []
    for i in range(len(c)):
        if i in seen:
            continue
        g = [i]
        seen.add(i)
        for x in g:
            for y in links[x] - seen:
                g.append(y)
                seen.add(y)
        cc.append(g)

    def rec(v):
        i = len(v)
        if i == len(c):
            yield v
            return
        for k in [0, 1]:
            if all((v[j] != b for j, b in bad[i, k])):
                yield from rec(v + [k])
    valid = []
    areas = []
    reg = {}
    for v in rec([]):
        z = L.Patch(p.tris)
        for i, b in enumerate(v):
            t = c[i][b]
            if not z.legal(t):
                break
            z.add(t)
        else:
            reg[frozenset((D.dkey(c[i][b]) for i, b in enumerate(v)))] = Sl.constraints(z.tris, rank)
            valid.append(v)
            areas.append(float(Sl.area(Sl.region(Sl.constraints(z.tris, rank)))))
    print('RESULT', step, list(map(len, cc)), len(valid), [round(a, 7) for a in sorted(areas)], flush=True)
    snap.append((set((D.dkey(t) for y in c for t in y)), reg))

def area(*c):
    return Sl.area(Sl.region(*c))
prev, ref = snap[0]
for opts, R in snap:
    assert prev <= opts
    old = {k for k, v in ref.items() if area(v) > 1e-09}
    now = {k & prev for k, v in R.items() if area(v) > 1e-09}
    assert old == now
    assert len(old) == sum((area(v) > 1e-09 for v in R.values())) == 8
    print('common', len(old), 'max region error', max((abs(area(ref[k & prev]) - area(ref[k & prev], v)) + abs(area(v) - area(ref[k & prev], v)) for k, v in R.items() if area(v) > 1e-09)))

```

</details>
