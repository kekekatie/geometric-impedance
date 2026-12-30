import collision_check as C
import numpy as np,json
A=C.A
results=json.loads((A.out/'accretion-results.json').read_text())
paths=[list(map(C.as_tile,r['path'])) for r in results['strip']]
for path in paths:
    assert len(path)==len(set(path))==100
    assert C.certify(path)['max_residual']==0
print('unique paths',len(set(tuple(p) for p in paths)))
for i,state in enumerate(C.states):
    n=next((i for i,t in enumerate(paths[0]) if t not in state.tiles),100)
    print('wave',i,'contiguous ray tiles',n)
