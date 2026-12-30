"""B17 and 48 fresh seeded pentagrids. First eligible trial in randomized column order
per ray, up to 30 rays per offset. Use exactly 16 prior tiles for every fresh fork.
Randomly select one locally admissible opposite-type move, before any side fill.
"""
import json, random, sys
from pathlib import Path
import numpy as np
import accretion as A
F,S=A.F,A.S
here=Path(__file__).resolve().parent
ns={}
exec((here/'search.py').read_text().split('rng=np.random')[0],ns)
def width(p,candidates,actual):
    wrong=[q for q in candidates if F.bit(q)!=F.bit(actual)]
    # Include all edge-sharing candidates, not merely the full prefix's local survivors.
    for k in range(1,len(p)+1):
        if not any(S.possible(p[-k:]+[q]) for q in wrong):return k
def examine(p,t,P,unit,rng=None):
    moves=S.moves(p,P,unit)
    assert t in moves
    wrong=[q for q in moves if F.bit(q)!=F.bit(t)]
    if not wrong:return
    edge=tuple(sorted(set(t)&set(p[-1])))
    assert len(edge)==2
    k=width(p,[q for q in F.adjacent(edge) if q!=p[-1]],t)
    if k is None:return
    def run(q):
        f=A.fill(p+[q],limit=24)
        return dict(tile=q,status=f['status'],batches=f['rows'][-1]['wave'],rows=f['rows'])
    picked=wrong if rng is None else [rng.choice(wrong)]
    control=run(t)
    assert control['status'] in ('choice required','horizon')
    return dict(prefix=p,width=k,n_wrong=len(wrong),wrong=[run(q) for q in picked],control=control)
def panel(seed):
    rng=random.Random(44000+seed); off=[rng.random(),rng.random()]
    w=ns['world'](*off); keys=list(w); v,e,_=ns['prepare'](w)
    cs=[F.centre(t) for t in keys if abs(F.centre(t))<10]
    for attempt in range(30):
        P,Q=rng.sample(cs,2)
        idx=ns['trace']((v,e,np.arange(len(keys))),P,Q)
        if idx is None:continue
        path=[keys[i] for i in idx];indices=list(range(16,len(path)))
        rng.shuffle(indices)
        for i in indices:
            result=examine(path[i-16:i],path[i],P,(Q-P)/abs(Q-P),rng)
            if result:
                return dict(seed=seed,offset=off,attempt=attempt,**result)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='b17':
        path,=[n[0] for n in S.nodes if F.contains(n[1],F.case['offsets'][1])]
        r=examine(path[:16],path[16],S.P,S.unit)
        (here/'b17.json').write_text(json.dumps(r,default=int))
        print('B17',r['width'],[(a['status'],a['batches'],a['rows'][-1]) for a in r['wrong']+[r['control']]],flush=True)
    else:
        for i in range(int(sys.argv[2]),int(sys.argv[3])):
            r=panel(i)
            (here/f'panel-{i:02}.json').write_text(json.dumps(r,default=int))
            print(i,None if not r else (r['width'],r['wrong'][0]['status'],r['wrong'][0]['batches']),flush=True)
