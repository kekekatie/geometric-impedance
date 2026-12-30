"""Independent centroid-segment clipping test, unit rhombus edges."""
import numpy as np, itertools, json
from collections import Counter
from pathlib import Path
d=np.exp(2j*np.pi*np.arange(5)/5)
def world(A,B):

    g=A*(d**2).real+B*(d**2).imag
    tiles={}
    for i,j in itertools.combinations(range(5),2):
        ab=np.array(list(itertools.product(range(-8,9),repeat=2)))
        xy=(ab-g[[i,j]])@np.linalg.inv(np.array([d[[i,j]].real,d[[i,j]].imag]))
        ks=np.ceil(xy@np.array([d.real,d.imag])+g).astype(int)
        ks[:,[i,j]]=ab
        for k in ks:
            h=k.copy(); h[[i,j]]+=1
            if abs((h+k)@d/2)>13: continue
            for v in (i,j):
                m=k.copy();m[v]+=1
                tri=np.array([k,m,h])@d
                key=tuple(map(tuple,[k,m,h]))
                tiles[key]=(tri,int(j-i in (2,3)))
    return tiles
def prepare(w):
    v=np.array([t for t,b in w.values()])
    return v,np.roll(v,-1,axis=1)-v,np.array([b for t,b in w.values()])
def trace(w,p,q):
    v,e,t=w
    u=(q-p)/abs(q-p)
    s=((v-p)*u.conjugate()).imag
    hit=(s.min(1)<0)&(s.max(1)>0)
    v,e,s=v[hit],e[hit],s[hit]
    xx=((v-p)*u.conjugate()).real
    sn=np.roll(s,-1,axis=1)
    with np.errstate(divide='ignore',invalid='ignore'):
        z=xx-s*(e*u.conjugate()).real/(sn-s)
    crossings=(s>0)!=(sn>0)
    lo=np.where(crossings,z,np.inf).min(1);hi=np.where(crossings,z,-np.inf).max(1)
    ix=np.flatnonzero((hi>1e-9)&(lo<abs(q-p)-1e-9))
    if np.any(abs(s[ix])<1e-6):return None
    ix=ix[np.argsort(lo[ix])]
    assert len(ix) and max(abs(hi[ix[:-1]]-lo[ix[1:]]),default=0)<1e-7
    return t[hit][ix]
rng=np.random.default_rng(317)
cnt=Counter();diffs=Counter(); example=None
for f in range(18):
    x=rng.random(2);th=rng.uniform(0,2*np.pi);y=x+rng.uniform(.03,.45)*np.array([np.cos(th),np.sin(th)])
    a,b=world(*x),world(*y)
    cs=sorted(k for k in a.keys()&b.keys() if abs(a[k][0].mean())<10)
    wa,wb=prepare(a),prepare(b)
    for _ in range(350):
        k,l=[cs[v] for v in rng.choice(len(cs),2,replace=False)]
        p,q=[a[key][0].mean() for key in (k,l)]
        s,t=trace(wa,p,q),trace(wb,p,q)
        if s is None or t is None:continue
        cnt['valid']+=1
        if len(s)!=len(t) or all(s==t):continue
        cnt['comparable_different']+=1
        h=int(sum(s!=t));delta=abs(int(s.sum()-t.sum()));diffs[delta]+=1
        if h==1:cnt['one']+=1
        if delta==1 and (example is None or (h,len(s))<(example['hamming'],len(example['words'][0]))):
            example=dict(hamming=h,field=f,offsets=[x.tolist(),y.tolist()],start=np.array(k).tolist(),end=np.array(l).tolist(),words=[''.join(map(str,z)) for z in (s,t)])
result=dict(counts=cnt,absolute_thin_count_difference=diffs,odd_example=example)
print(result)
Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2))

