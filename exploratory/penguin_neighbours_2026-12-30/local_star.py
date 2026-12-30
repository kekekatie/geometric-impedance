"""Compare an unmarked, single-vertex attachment rule to full prefix compatibility.
Positive-area regular pentagrid stars only. Local tests share no offset."""
import json
from functools import lru_cache
from pathlib import Path
import numpy as np
import front as F
from collections import Counter

square=[np.array(p) for p in ((-32,-32),(32,-32),(32,32),(-32,32))]
def possible(tiles):
    p=square
    for t in tiles:
        p=F.region(p,t)
        if F.area(p)<=1e-12:return False
    return True

@lru_cache(None)
def permitted_star(pattern):
    # Translate the tested vertex to each admissible lift layer. Tangential
    # integer translations at fixed layer only translate physical/internal origins.
    # At a regular pair intersection the base height is 1 or 2 (sum of three
    # strict ceiling residuals); triangle vertices therefore occupy layers 1..4.
    for layer in range(1,5):
        shift=np.array([layer,0,0,0,0])
        if possible([F.key(np.array(t)+shift) for t in pattern]):
            return True
    return False

def local(past,t):
    if t in past:return False
    for vertex in t:
        incident=[x for x in past if vertex in x]+[t]
        pattern=tuple(sorted(F.key(np.array(x)-vertex) for x in incident))
        if not permitted_star(pattern):return False
    return True

def inspect(path,P,unit):
    data=[]
    for i in range(1,len(path)):
        past=path[:i];tile=past[-1]
        z=(np.array(tile)@F.d-P)*unit.conjugate()
        exits=[(a.real-a.imag*(b-a).real/(b-a).imag,j) for j,(a,b) in enumerate(zip(z,np.roll(z,-1))) if a.imag*b.imag<0]
        j=max(exits)[1];edge=tuple(sorted((tile[j],tile[(j+1)%3])))
        cand=[q for q in F.adjacent(edge) if q!=tile]
        menus=[[q for q in cand if local(past,q)],[q for q in cand if possible(past+[q])]]
        assert path[i] in menus[1] and set(menus[1])<=set(menus[0])
        data.append(dict(local=sorted(set(map(F.bit,menus[0]))),full=sorted(set(map(F.bit,menus[1]))),placements=list(map(len,menus))))
    return data
report={}
for name,u,v in [('forward',F.start,F.end),('reverse',F.end,F.start)]:
    nodes=F.tree(u,v);P=F.centre(u);unit=(F.centre(v)-P)/abs(F.centre(v)-P)
    for arm,off in zip('AB',F.case['offsets']):
        path,=[n[0] for n in nodes if F.contains(n[1],off)]
        rows=inspect(path,P,unit)
        for i,row in enumerate(rows):row['column']=i+2 if name=='forward' else 23-i
        print(name,arm,'locally/globally forced types',*[sum(len(r[key])==1 for r in rows) for key in ('local','full')],[(r['column'],r['local'],r['full']) for r in rows if r['column'] in (11,16,17)])
        report[name+arm]=rows
Path(__file__).with_name('local-star-results.json').write_text(json.dumps(report,indent=2))
# Lay the locally admitted, globally wrong type; enumerate local continuations.
def moves(path,P,unit):
    t=path[-1];z=(np.array(t)@F.d-P)*unit.conjugate()
    assert min(abs(z.imag))>1e-7
    hits=[(a.real-a.imag*(b-a).real/(b-a).imag,i) for i,(a,b) in enumerate(zip(z,np.roll(z,-1))) if a.imag*b.imag<0]
    i=max(hits)[1]; e=tuple(sorted((t[i],t[(i+1)%3])))
    return [q for q in F.adjacent(e) if local(path,q)]
nodes=F.tree(F.start,F.end);P=F.centre(F.start);unit=(F.centre(F.end)-P)/abs(F.centre(F.end)-P)
extra={}
for arm,off,col in zip('AB',F.case['offsets'],(16,17)):
    path,=[n[0] for n in nodes if F.contains(n[1],off)]
    prefix=path[:col-1]
    frontier=[prefix+[q] for q in moves(prefix,P,unit) if F.bit(q)!=F.bit(path[col-1])]
    counts={col:len(frontier)};stops={}
    for step in range(col+1,25):
        nxt=[];dead=0
        for p in frontier:
            m=moves(p,P,unit);dead+=not bool(m)
            nxt.extend(p+[q] for q in m)
        stops[step]=dead;counts[step]=len(nxt);frontier=nxt
    extra[arm]=dict(counts=counts,dead_before_column=stops)
    print(arm,extra[arm])
Path(__file__).with_name('wrong-move-results.json').write_text(json.dumps(extra,indent=2))
