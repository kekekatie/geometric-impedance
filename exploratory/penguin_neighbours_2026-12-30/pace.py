"""Matched A16-panel schedule experiment. Radius in unit rhombus edge lengths."""
import hashlib,json,sys
from functools import lru_cache
from pathlib import Path
import accretion as A
here=Path(__file__).resolve().parent
tile=lambda t:tuple(tuple(v) for v in t)
@lru_cache(None)
def priority(t):
    return hashlib.sha256(json.dumps(t,default=int,separators=(',',':')).encode()).digest()
def replay(prefix,q,mode):
    p=A.Patch(prefix+[q]); center=A.F.centre(q); counts=[0,0,0]; trace=[]
    for step in range(121):
        menus=p.menus()
        forced=sorted({opts[0] for opts in menus.values() if len(opts)==1})
        if any(not opts for opts in menus.values()):status='blocked'
        elif not forced:status='choice required'
        else:
            staged=A.Patch(p.tiles)
            for t in forced:
                if not staged.local(t):break
                staged.add(t)
            else:
                if step==120:raise RuntimeError('unresolved horizon')
                added=forced if mode=='full' else sorted(forced,key=priority,reverse=mode=='reverse')[:(len(forced)+1)//2]
                for t in added:
                    p.add(t)
                    distance=abs(A.F.centre(t)-center)
                    for j in range(3):counts[j]+=int(distance<=j+1+1e-9)
                trace.append(added)
                continue
            status='incompatible compulsory batch'
        return dict(status=status,steps=step,near=counts,total=len(p.tiles)-len(prefix)-1,trace=trace)
for i in range(int(sys.argv[1]),int(sys.argv[2])):
    f=json.loads((here/f'panel-{i:02}.json').read_text())
    q=tile(f['wrong'][0]['tile']); prefix=list(map(tile,f['prefix']))
    out=dict(seed=i,width=f['width'])
    for mode in ['full','half','reverse']:
        out[mode]=replay(prefix,q,mode)
    orig=f['wrong'][0]; assert (out['full']['status'],out['full']['steps'],out['full']['total'])==(orig['status'],orig['batches'],orig['rows'][-1]['tiles']-17)
    (here/f'pace-{i:02}.json').write_text(json.dumps(out,default=int))

