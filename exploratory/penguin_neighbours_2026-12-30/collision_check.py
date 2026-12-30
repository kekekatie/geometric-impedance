"""Diagnose both blocked edges and verify physical mesh and integer loop closure."""
import accretion as A
import numpy as np
import json
from itertools import combinations
S,F=A.S,A.F
r=json.loads((A.out/'accretion-results.json').read_text())
as_tile=lambda t:tuple(map(tuple,t))
def certify(ts):
    # Merge by physical location before integrating integer edge increments;
    # a nonzero all-ones lift shift would be visible on a physical circuit.
    points={};adj={}; edge_set=set()
    for t in ts:
        for v,w in A.edges(t):
            ids=[]
            for k in (v,w):
                z=k@F.d;key=(round(z.real,8),round(z.imag,8));ids.append(key)
                points.setdefault(key,set()).add(k)
            a,b=ids; inc=np.subtract(w,v)
            adj.setdefault(a,[]).append((b,inc));adj.setdefault(b,[]).append((a,-inc))
            edge_set.add(tuple(sorted(ids)))
    root=next(iter(adj));stack=[root]; lifts={root:np.zeros(5,int)};res=0
    while stack:
        a=stack.pop()
        for b,inc in adj[a]:
            x=lifts[a]+inc
            if b not in lifts:lifts[b]=x;stack.append(b)
            else:res=max(res,max(abs(lifts[b]-x)))
    assert len(lifts)==len(adj)
    # Separating-axis test on all triangle pairs, shared edges allowed.
    tris=np.array([np.array(t)@F.d for t in ts])
    for a,b in combinations(tris,2):
        axes=1j*np.concatenate([np.roll(t,-1)-t for t in (a,b)])
        x=(axes[:,None].conj()*a).real;y=(axes[:,None].conj()*b).real
        assert min(np.minimum(x.max(1),y.max(1))-np.maximum(x.min(1),y.min(1)))<1e-8
    return dict(cycle_rank=len(edge_set)-len(lifts)+1,max_residual=int(res),physical_aliases=sum(len(s)>1 for s in points.values()))
def legal(vertex,q,p):
    pat=tuple(sorted(F.key(np.array(t)-vertex) for t in p.verts[vertex]|{q}))
    return S.permitted_star(pat)
p=A.Patch(A.bad)
events=[[as_tile(t) for t in w] for w in r['wrong']['events']]
states=[p]
for wave in events:
    p=A.Patch(p.tiles)
    for t in reversed(wave):
        assert p.local(t)
        p.add(t)
    states.append(p)
print('loop tests',[certify(p.tiles) for p in states])
details=[]
for edge,menu in p.menus().items():
    if menu:continue
    owner,=p.verts[edge[0]]&p.verts[edge[1]]
    # Baseline edge choices before any constraints except the owner.
    options=[q for q in F.adjacent(edge) if S.local([owner],q)]
    reasons=[[j for j,v in enumerate((*edge,next(v for v in q if v not in edge))) if not legal(v,q,p)] for q in options]
    details.append(dict(edge=edge,owner=owner,types=list(map(F.bit,options)),rejecting_vertex_indices=reasons))
    print('blocked',edge,'options',list(map(F.bit,options)), 'rejected by',reasons)
(A.out/'collision-check.json').write_text(json.dumps(dict(mesh=[certify(p.tiles) for p in states],blocked=details),default=int))
