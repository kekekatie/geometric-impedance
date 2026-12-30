"""A16 strip and side-fill pilot. Seed ends at 16. Use the previous local star rule."""
import json, random, itertools, collections, sys
from pathlib import Path
import numpy as np
import local_star as S
F=S.F
out=Path(__file__).resolve().parent
hit,=[n[0] for n in S.nodes if F.contains(n[1],F.case['offsets'][0])]
prefix=hit[:15]
wrong,=[q for q in S.moves(prefix,S.P,S.unit) if F.bit(q)=='1']
bad=prefix+[wrong]; good=hit[:16]
def serial(x):
    return json.loads(json.dumps(x,default=int))
def strip(seed):
    rng=random.Random(seed); p=bad.copy()
    while len(p)<100:
        try: opts=S.moves(p,S.P,S.unit)
        except AssertionError:return dict(n=len(p),status='vertex')
        if not opts:return dict(n=len(p),status='jam')
        p.append(rng.choice(opts))
    return dict(n=len(p),status='reached',path=p)
def edges(t):
    return [tuple(sorted((a,b))) for a,b in zip(t,t[1:]+t[:1])]
class Patch:
    def __init__(self,ts):
        self.tiles=set();self.verts=collections.defaultdict(set);self.rim=set()
        for t in ts:self.add(t)
    def add(self,t):
        self.tiles.add(t)
        for v in t:self.verts[v].add(t)
        self.rim.symmetric_difference_update(edges(t))
    def local(self,t):
        return S.local(set.union(*(self.verts[v] for v in t)),t)
    def menus(self):
        return {e:[q for q in F.adjacent(e) if self.local(q)] for e in sorted(self.rim)}
def fill(ts,limit=24):
    p=Patch(ts);rows=[];events=[]
    for wave in range(limit+1):
        menus=p.menus()
        zero=[e for e,qs in menus.items() if not qs]
        forced=sorted({qs[0] for qs in menus.values() if len(qs)==1})
        rows.append(dict(wave=wave,tiles=len(p.tiles),rim=len(menus),blocked=len(zero),forced=len(forced)))
        if zero:
            return dict(status='blocked',rows=rows,edge=zero[0],events=events)
        staged=Patch(p.tiles)
        for i,t in enumerate(forced):
            if not staged.local(t):
                conflicts=[]
                for prev in forced[:i]:
                    if set(t)&set(prev):
                        incident=set.union(*(p.verts[v] for v in t))
                        if not S.local(incident|{prev},t):conflicts.append(prev)
                return dict(status='incompatible compulsory batch',rows=rows,first=t,opponents=conflicts,events=events)
            staged.add(t)
        if not forced:return dict(status='choice required',rows=rows,events=events)
        events.append(forced);p=staged
    return dict(status='horizon',rows=rows,events=events)
if __name__=='__main__':
    runs=[strip(i) for i in range(16)]
    print('strip',[(r['n'],r['status']) for r in runs],flush=True)
    results=dict(strip=runs)
    for name,p in [('wrong',bad),('correct',good)]:
        v=fill(p)
        print(name,v['status'],v['rows'],flush=True)
        results[name]=v
    (out/'accretion-results.json').write_text(json.dumps(results,default=int))
