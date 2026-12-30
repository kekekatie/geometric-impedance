"""Search two regular pentagrid patches for the (0,1,2) hexagon and original line cell."""
from pathlib import Path
exec(Path(__file__).with_name('search.py').read_text().split('rng=np.random')[0])
eye=np.eye(5,dtype=int)
def faces(k,side):
    result=[]
    for j,sg in enumerate((1,-1,1)):
        i,l=[x for x in range(3) if x!=j]
        lo=k+(eye[j] if side*sg>0 else 0)
        for m in (i,l): result.append(tuple(map(tuple,[lo,lo+eye[m],lo+eye[i]+eye[l]])))
    return result
rng=np.random.default_rng(799)
corners=np.array([sum(d[j] for j in range(3) if mask>>j&1) for mask in range(8)])
original_sign=np.sign((corners*np.exp(-1j*.08493035205)).imag-.6118800123410999)
def word(bits):return ''.join(map(str,bits))
def plain(k):return np.asarray(k).tolist()
found=0
for f in range(500):
    x=rng.random(2); angle=rng.uniform(0,2*np.pi);y=x+rng.uniform(.03,.45)*np.array([np.cos(angle),np.sin(angle)])
    a,b=world(*x),world(*y)
    # One side has the (0,1) rhombus at base k.
    bases={k for k,m,h in a.keys()^b.keys() if tuple(np.array(h)-k)==(1,1,0,0,0)}
    for k in sorted(bases):
        for sign in (1,-1):
            fa,fb=faces(np.array(k),sign),faces(np.array(k),-sign)
            if not all(i in a for i in fa) or not all(i in b for i in fb):continue
            found+=1
            origin=k@d
            keys=sorted(t for t in a.keys()&b.keys() if abs(a[t][0].mean())<11)
            z=np.array([a[t][0].mean()-origin for t in keys])
            for i,p in enumerate(z):
                delta=z-p
                length=abs(delta)
                unit=delta/np.where(length==0,1,length)
                pos=(corners[None,:]-p)*unit[:,None].conj()
                good=np.all(pos.imag*original_sign>1e-6,axis=1)&(pos.real.min(1)>0)&(pos.real.max(1)<length)
                for j in np.flatnonzero(good):
                    worlds=[a,b]; P=p+origin;Q=z[j]+origin
                    ws=[trace(prepare(w),P,Q) for w in worlds]
                    if any(t is None for t in ws):continue
                    if len(ws[0])!=len(ws[1]):continue
                    # Compute local words and face indices along both full walks by tracing unique triangle labels.
                    details=[]
                    for w,fs,s in zip(worlds,[fa,fb],ws):
                        v,e,_=prepare(w)
                        seq=trace((v,e,np.arange(len(v))),P,Q)
                        lookup=list(w)
                        local=[n for n,u in enumerate(seq) if lookup[u] in fs]
                        assert len(local)==4
                        details.append(dict(word=word(s),local_columns=[n+1 for n in local],local_word=word(s[local])))
                    if details[0]['local_columns']!=details[1]['local_columns']:continue
                    mm=(np.flatnonzero(ws[0]!=ws[1])+1).tolist()
                    result=dict(field=f,offsets=[x.tolist(),y.tolist()],base=plain(k),sign=sign,start=plain(keys[i]),finish=plain(keys[j]),walks=details,mismatches=mm)
                    print(result,flush=True)
                    Path(__file__).with_name('extension.json').write_text(json.dumps(result,indent=2))
                    raise SystemExit
print('hexagons tested',found)
