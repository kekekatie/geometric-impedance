"""Cross-check every reported leaf against a separately generated finite pentagrid."""
import front as F
import numpy as np
ns={}
exec((F.here/'search.py').read_text().split('rng=np.random')[0],ns)
for name,u,v in [('forward',F.start,F.end),('reverse',F.end,F.start)]:
    nodes=F.tree(u,v)
    origin=F.centre(u)
    unit=(F.centre(v)-origin)/abs(F.centre(v)-origin)
    ends=[]
    for path,poly,*_ in nodes:
        w=ns['world'](*np.mean(poly,axis=0))
        assert all(t in w for t in path)
        z=(np.array(path[-1])@F.d-origin)*unit.conjugate()
        h=[a.real-a.imag*(b-a).real/(b-a).imag for a,b in zip(z,np.roll(z,-1)) if a.imag*b.imag<0]
        verts,edges,_=ns['prepare'](w)
        idx=ns['trace']((verts,edges,np.arange(len(w))),origin,origin+unit*np.mean(h))
        keys=list(w)
        assert [keys[i] for i in idx]==path
        ends.append(path[-1])
    print(name,len(nodes),'paths independently traced;',len(set(ends)),'distinct final tiles')
