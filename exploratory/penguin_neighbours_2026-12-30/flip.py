"""Enumerate generic line types through each three-direction zonotope flip.
The two stepped surfaces of the projected 3-cube are selected by the kernel signs.
"""
import itertools, json
from pathlib import Path
import numpy as np
d=np.exp(2j*np.pi*np.arange(5)/5)
summary=[]
for axes in itertools.combinations(range(5),3):
    dirs=d[list(axes)]
    cr=lambda z,w:(z.conjugate()*w).imag
    kern=[cr(dirs[1],dirs[2]),cr(dirs[2],dirs[0]),cr(dirs[0],dirs[1])]
    worlds=[]
    for side in (1,-1):
        ts=[]
        for j in range(3):
            a,b=[i for i in range(3) if i!=j]
            k=dirs[j] if side*kern[j]>0 else 0j
            for m in (dirs[a],dirs[b]):
                ts.append(([k,k+m,k+dirs[a]+dirs[b]],int(axes[b]-axes[a] in (2,3))))
        worlds.append(ts)
    pts=np.array([sum(dirs[i] for i in range(3) if mask>>i&1) for mask in range(8)])
    angles=sorted(set(round(float(np.angle(p-q)%np.pi),10)%round(np.pi,10) for p,q in itertools.combinations(pts,2)))
    hist={}
    for lo,hi in zip(angles,angles[1:]+[angles[0]+np.pi]):
        tangent=np.exp(1j*(lo+hi)/2)
        heights=sorted((pts*tangent.conjugate()).imag)
        for l,h in zip(heights,heights[1:]):
            if h-l<1e-9: continue
            words=[]
            for ts in worlds:
                hits=[]
                for vs,label in ts:
                    v=np.array(vs)*tangent.conjugate()
                    ends=[]
                    for p,q in zip(v,np.roll(v,-1)):
                        if (p.imag>(l+h)/2)!=(q.imag>(l+h)/2):
                            ends.append(p.real+(q.real-p.real)*((l+h)/2-p.imag)/(q.imag-p.imag))
                    if ends:hits.append((min(ends),label))
                words.append([t for x,t in sorted(hits)])
            s,t=words
            key='unequal' if len(s)!=len(t) else str(sum(a!=b for a,b in zip(s,t)))
            if axes==(0,1,2) and key=='1' and key not in hist: print('local example',float(np.angle(tangent)),(l+h)/2,words)
            hist[key]=hist.get(key,0)+1
    summary.append(dict(axes=axes,counts=hist))
print(summary)
Path(__file__).with_name('flip-results.json').write_text(json.dumps(summary,indent=2))

