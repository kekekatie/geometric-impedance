"""Finite-horizon pentagrid prefix construction with an extendibility test."""
import json,itertools
from pathlib import Path
from functools import lru_cache
from collections import Counter
import numpy as np
here=Path(__file__).resolve().parent
case=json.loads((here/'extension.json').read_text())
d=np.exp(2j*np.pi*np.arange(5)/5)
D=np.c_[d.real,d.imag]
G=np.c_[(d*d).real,(d*d).imag]
I=np.eye(5,dtype=int)
def key(t):return tuple(map(tuple,t))
def axes(t):
    return sorted(np.flatnonzero(np.subtract(t[2],t[0])))
def bit(t):
    i,j=axes(t)
    return str(int(j-i in (2,3)))
@lru_cache(None)
def planes(t):
    k=np.array(t[0]); ij=axes(t)
    # For each of the three remaining families, k_l-1 < line value < k_l.
    inv=np.linalg.inv(D[ij])
    h=D@inv@k[ij]; m=G-D@inv@G[ij]
    return [(sg*m[l],sg*(k[l]-h[l]-(sg<0))) for l in range(5) if l not in ij for sg in [1,-1]]
def region(poly,t):
    for m,b in planes(t):
        if len(poly)<3:return []
        out=[]
        for a,c in zip(poly,poly[1:]+poly[:1]):
            x,y=a@m-b,c@m-b
            if x<=0:out.append(a)
            if (x<0<y) or (y<0<x):out.append(a+(c-a)*(x/(x-y)))
        poly=out
    return poly
def area(poly):
    if len(poly)<3:return 0.
    p=np.array(poly)-poly[0]
    return abs(p[:,0]@np.roll(p[:,1],-1)-p[:,1]@np.roll(p[:,0],-1))/2
@lru_cache(None)
def adjacent(edge):
    u,v=edge; res=set()
    for i,j in itertools.combinations(range(5),2):
        for shift in (0,I[i],I[j],I[i]+I[j]):
            k=np.array(u)-shift
            for l in (i,j):
                t=key([k,k+I[l],k+I[i]+I[j]])
                if u in t and v in t:res.add(t)
    return sorted(res)
def centre(t):return np.mean(np.array(t)@d)
def contains(poly,o):
    p=np.array(poly)
    z=np.roll(p,-1,axis=0)-p
    cross=z[:,0]*(o-p)[:,1]-z[:,1]*(o-p)[:,0]
    return min(cross)>-1e-11 or max(cross)<1e-11
def tree(first,last):
    P=centre(first); direction=(centre(last)-P)/abs(centre(last)-P)
    square=[np.array(z) for z in [(-32,-32),(32,-32),(32,32),(-32,32)]]
    initial=region(square,first)
    assert max(abs(np.asarray(initial)).flat)<31
    nodes=[([first],initial,1.,[],[])]
    for step in range(1,24):
        nxt=[]
        for path,poly,prob,choices,labels in nodes:
            t=path[-1];z=(np.array(t)@d-P)*direction.conjugate()
            if min(abs(z.imag))<1e-7:raise ValueError(('vertex',step,t))
            hits=[(a.real-a.imag*(b-a).real/(b-a).imag,i) for i,(a,b) in enumerate(zip(z,np.roll(z,-1))) if a.imag*b.imag<0]
            i=max(hits)[1]; edge=tuple(sorted((t[i],t[(i+1)%3])))
            subs=[]
            for cand in adjacent(edge):
                if cand==t:continue
                sub=region(poly,cand)
                if area(sub)>1e-12:subs.append((cand,sub))
            assert abs(sum(area(p) for _,p in subs)-area(poly))<1e-9
            for cand,sub in subs:
                nxt.append((path+[cand],sub,prob/len(subs),choices+[len(subs)],labels+[len(set(bit(u) for u,_ in subs))]))
        nodes=nxt
    return nodes
def describe(nodes,reverse):
    actual=[]
    for off,w in zip(case['offsets'],case['walks']):
        hit,=[n for n in nodes if contains(n[1],off)]
        word=''.join(map(bit,hit[0]))
        assert word==(w['word'][::-1] if reverse else w['word'])
        actual.append(hit)
    stats=[dict(free_tile_columns=[i+2 for i,x in enumerate(n[3]) if x>1],free_type_columns=[i+2 for i,x in enumerate(n[4]) if x>1]) for n in actual]
    stop=8 if reverse else 11 # first mismatch encountered from this end
    groups=[[n for n in nodes if n[0][:stop]==a[0][:stop]] for a in actual]
    assert actual[0][0][:stop-1]==actual[1][0][:stop-1]
    readings=[]
    for ga,gb in itertools.product(*groups):
        wa,wb=[''.join(map(bit,n[0])) for n in (ga,gb)]
        mm=tuple(i+1 for i,(a,b) in enumerate(zip(wa,wb)) if a!=b)
        readings.append((mm,area(ga[1])*area(gb[1]),ga[2]*gb[2]))
    witnesses={}
    for label,n in zip('AB',groups):
        ws={}
        for path,p,*_ in n:
            w=''.join(map(bit,path))
            ws.setdefault(w,np.mean(p,axis=0).tolist())
        witnesses[label]=ws
    return dict(total_paths=len(nodes),actual=stats,prefix_length=stop,continuations=list(map(len,groups)),words_and_interior_offsets=witnesses,
        columns_always_different=sorted(set.intersection(*(set(r[0]) for r in readings))),
        min_mismatches=min(len(r[0]) for r in readings),max_mismatches=max(len(r[0]) for r in readings),
        patterns=[dict(columns=k,combinations=sum(r[0]==k for r in readings),area_fraction=sum(r[1] for r in readings if r[0]==k)/sum(r[1] for r in readings),uniform_choice_fraction=sum(r[2] for r in readings if r[0]==k)/sum(r[2] for r in readings)) for k in sorted(set(r[0] for r in readings))])
start,end=map(key,(case['start'],case['finish']))
result={}
for name,u,v in [('forward',start,end),('reverse',end,start)]:
    nodes=tree(u,v)
    result[name]=describe(nodes,name=='reverse')
    r=result[name]
    print(name,{k:v for k,v in r.items() if k not in ('patterns','words_and_interior_offsets')},'patterns',len(r['patterns']))
    print('first patterns',r['patterns'][:3])
(here/'prefix-results.json').write_text(json.dumps(result,indent=2,default=int))

