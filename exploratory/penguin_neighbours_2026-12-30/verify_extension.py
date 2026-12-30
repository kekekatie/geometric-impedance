"""Rebuild with enlarged bounds, then walk edge neighbours instead of sorting intersections."""
import json
import itertools
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
case=json.loads((here/'extension.json').read_text())
d=np.exp(2j*np.pi*np.arange(5)/5)
def key(v):return tuple(map(tuple,v))
start,finish=[key(case[name]) for name in ('start','finish')]
P,Q=[np.mean(np.array(t)@d) for t in (start,finish)]
direction=(Q-P)/abs(Q-P)
for off,expected in zip(case['offsets'],case['walks']):
    g=off[0]*(d*d).real+off[1]*(d*d).imag
    tiles={}; neighbours={}
    for i,j in itertools.combinations(range(5),2):
        for m,n in itertools.product(range(-12,13),repeat=2):
            z=np.linalg.solve([[d[i].real,d[i].imag],[d[j].real,d[j].imag]],[m-g[i],n-g[j]])
            vals=z[0]*d.real+z[1]*d.imag+g
            k=np.ceil(vals).astype(int); k[i]=m;k[j]=n
            di,dj=np.eye(5,dtype=int)[[i,j]]; h=k+di+dj
            if abs((k+h)@d/2)>16:continue
            for middle in (k+di,k+dj):
                t=key([k,middle,h]);tiles[t]=int(j-i in (2,3))
                for a,b in zip(t,t[1:]+t[:1]):neighbours.setdefault(tuple(sorted((a,b))),[]).append(t)
    t=start; sequence=[]; clearance=100
    while True:
        sequence.append(t)
        z=(np.array(t)@d-P)*direction.conjugate()
        clearance=min(clearance,min(abs(z.imag)))
        if t==finish:break
        hits=[]
        for i in range(3):
            a,b=z[i],z[(i+1)%3]
            if a.imag*b.imag<0:
                hits.append((a.real-a.imag*(b-a).real/(b-a).imag,i))
        assert len(hits)==2
        i=max(hits)[1];edge=tuple(sorted((t[i],t[(i+1)%3])))
        other,=[x for x in neighbours[edge] if x!=t]
        assert other not in sequence
        t=other
    assert ''.join(str(tiles[t]) for t in sequence)==expected['word']
    assert clearance>1e-6
    print('edge traversal confirmed',len(sequence),'triangles; clearance',clearance)
