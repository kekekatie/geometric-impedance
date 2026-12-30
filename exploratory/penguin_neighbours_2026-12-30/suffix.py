"""Shortest observable suffix on the two original branches; verify legal alternatives."""
from pathlib import Path
import json
import numpy as np
here=Path(__file__).resolve().parent
import front as F
ns={}
exec((here/'search.py').read_text().split('rng=np.random')[0],ns)
report=[]
for name,u,v in [('forward',F.start,F.end),('backward',F.end,F.start)]:
    nodes=F.tree(u,v)
    P=F.centre(u); unit=(F.centre(v)-P)/abs(F.centre(v)-P)
    for arm,off in zip('AB',F.case['offsets']):
        path,=[n[0] for n in nodes if F.contains(n[1],off)]
        for col in (11,16,17):
            idx=col-1 if name=='forward' else 24-col
            t=path[idx-1]
            z=(np.array(t)@F.d-P)*unit.conjugate()
            hits=[(a.real-a.imag*(b-a).real/(b-a).imag,i) for i,(a,b) in enumerate(zip(z,np.roll(z,-1))) if a.imag*b.imag<0]
            i=max(hits)[1]; edge=tuple(sorted((t[i],t[(i+1)%3])))
            rows=[]
            for size in range(1,idx+1):
                recent=path[idx-size:idx]
                p=[np.array(x) for x in ((-32,-32),(32,-32),(32,32),(-32,32))]
                for tile in recent:p=F.region(p,tile)
                assert max(abs(np.array(p)).flat)<31
                opts=[]
                for q in F.adjacent(edge):
                    if q==t:continue
                    sub=F.region(p,q)
                    if F.area(sub)<1e-12:continue
                    o=np.mean(sub,axis=0)
                    w=ns['world'](*o)
                    assert q in w and all(tile in w for tile in recent)
                    opts.append(dict(bit=F.bit(q),tile=q,offset=o.tolist(),area=F.area(sub)))
                assert abs(sum(r['area'] for r in opts)-F.area(p))<1e-9
                rows.append(opts)
            ans=[j+1 for j,row in enumerate(rows) if len(set(r['bit'] for r in row))==1]
            print(name,arm,col,'edge',round(abs(z[i]-z[(i+1)%3]),5),'min',min(ans,default=None),'immediate',[r['bit'] for r in rows[0]])
            report.append(dict(direction=name,arm=arm,column=col,min_suffix=min(ans,default=None),options=rows))
(here/'suffix-results.json').write_text(json.dumps(report,default=int))
