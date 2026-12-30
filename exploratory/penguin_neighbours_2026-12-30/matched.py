"""Enumerate equal-sized subsets of compulsory nearby arrivals at recorded
pre-batch states of each schedule. Compare with zero or the observed outside
additions, held identical in both copies. Batches are synchronous."""
from pathlib import Path
from itertools import combinations
from collections import Counter
from functools import lru_cache
import json,sys
import accretion as A
here=Path(__file__).resolve().parent
tile=lambda t:tuple(map(tuple,t))
read=lambda p:json.loads((here/p).read_text())
def diagnose(p):
    menus=p.menus()
    if any(not a for a in menus.values()):return 'blocked'
    forced=sorted({a[0] for a in menus.values() if len(a)==1})
    stage=A.Patch(p.tiles)
    for t in forced:
        if not stage.local(t):return 'collision'
        stage.add(t)
    return 'open' if forced else 'choice'
def warning(s):return s in ('blocked','collision')
def compare(base,near,outside):
    fixed=A.Patch(base.tiles)
    for t in outside:
        assert fixed.local(t)
        fixed.add(t)
    @lru_cache(None)
    def state(indices):
        p=A.Patch(fixed.tiles)
        for i in indices:
            assert p.local(near[i])
            p.add(near[i])
        return diagnose(p)
    if warning(state(())):return dict(reason='outside alone warns')
    for k in range(1,len(near)):
        opened=None; warned=None
        for pick in combinations(range(len(near)),k):
            if warning(state(pick)):warned=pick
            else:opened=pick
            if opened is not None and warned is not None:
                # Swap one tile at a time along a path joining these equal-sized sets.
                current=set(opened)
                for a,b in zip(sorted(current-set(warned)),sorted(set(warned)-current)):
                    old=sorted(current);current.remove(a);current.add(b)
                    new=sorted(current)
                    if warning(state(tuple(new))):break
                assert not warning(state(tuple(old))) and warning(state(tuple(new)))
                # Absolute minimum subset of winning batch sufficient on fixed background.
                for j in range(1,k+1):
                    small=[c for c in combinations(new,j) if warning(state(c))]
                    if small:break
                return dict(k=k,trigger_size=j,min_triggers=small,safe=old,warning=new,
                            status=state(tuple(new)),comparisons=state.cache_info().misses)
    return dict(reason='no split',comparisons=state.cache_info().misses)
def run(i):
    panel=read(f'panel-{i:02}.json');hist=read(f'pace-{i:02}.json')
    q=tile(panel['wrong'][0]['tile']); seed=list(map(tile,panel['prefix']))+[q]
    centre=A.F.centre(q);rows=[];seen={}
    for mode in ('full','half','reverse'):
        batches=[list(map(tile,b)) for b in hist[mode]['trace']]
        if not batches:continue
        base=A.Patch(seed+[t for b in batches[:-1] for t in b])
        assert not warning(diagnose(base))
        ready=sorted({m[0] for m in base.menus().values() if len(m)==1})
        near=[t for t in ready if abs(A.F.centre(t)-centre)<=2+1e-9]
        far=tuple(sorted(set(batches[-1])-set(near)))
        for fixed in dict.fromkeys([(),far]):
            key=(frozenset(base.tiles),fixed)
            if key not in seen:seen[key]=compare(base,near,fixed)
            rows.append(dict(mode=mode,base_size=len(base.tiles),outside=fixed,near=near,**seen[key]))
    # A one-tile witness is already minimal. Otherwise search earlier states,
    # including the start of the run, for any witness or a smaller one.
    for mode in ('full','half','reverse'):
        batches=[list(map(tile,b)) for b in hist[mode]['trace']]
        base=A.Patch(seed)
        for step,batch in enumerate(batches[:-1]):
            if any(r.get('k')==1 for r in rows):break
            ready=sorted({m[0] for m in base.menus().values() if len(m)==1})
            near=[t for t in ready if abs(A.F.centre(t)-centre)<=2+1e-9]
            far=tuple(sorted(set(batch)-set(near)))
            for fixed in dict.fromkeys([(),far]):
                key=(frozenset(base.tiles),fixed)
                if key in seen:continue
                seen[key]=compare(base,near,fixed)
                rows.append(dict(mode=mode,step=step,base_size=len(base.tiles),outside=fixed,near=near,**seen[key]))
            for t in batch:base.add(t)
    obj=dict(fork=i,width=panel['width'],original=hist['full']['status'],instant=not hist['full']['trace'],tests=rows)
    (here/f'match-{i:02}.json').write_text(json.dumps(obj,default=int))
for i in range(int(sys.argv[1]),int(sys.argv[2])):run(i)
