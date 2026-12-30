"""Fork 24. With pre-final state fixed, apply each final-batch tile in isolation."""
import json
from itertools import combinations
from pathlib import Path
import accretion as A
here=Path(__file__).resolve().parent
read=lambda name:json.loads((here/name).read_text())
tile=lambda t:tuple(map(tuple,t))
p=read('panel-24.json')
seed=list(map(tile,p['prefix']))+[tile(p['wrong'][0]['tile'])]
def diagnose(patch):
    menus=patch.menus()
    if any(not x for x in menus.values()):return 'blocked',menus
    staged=A.Patch(patch.tiles)
    for q in sorted({x[0] for x in menus.values() if len(x)==1}):
        if not staged.local(q):return 'incompatible compulsory batch',menus
        staged.add(q)
    return 'open',menus
out={}
for mode in ('full','half','reverse'):
    history=read('pace-24.json')[mode]
    batches=[list(map(tile,b)) for b in history['trace']]
    base=A.Patch(seed+[q for b in batches[:-1] for q in b])
    status,old=diagnose(base)
    assert status=='open'
    def trial(qs):
        patch=A.Patch(base.tiles)
        for q in qs:
            assert patch.local(q)
            patch.add(q)
        status,m=diagnose(patch)
        losses=sum(len(set(old[e])-set(m[e])) for e in old.keys() & m.keys())
        return dict(status=status,losses_on_still_exposed_edges=losses)
    batch=batches[-1]
    assert trial(batch)['status']==history['status']
    singles=[trial([q]) for q in batch]
    minimum=[]
    for k in range(1,len(batch)+1):
        minimum=[ids for ids in combinations(range(len(batch)),k) if trial([batch[i] for i in ids])['status']!='open']
        if minimum:break
    out[mode]=dict(tiles=batch,singles=singles,smallest_warning_subsets=minimum)
    print(mode,len(batch),'singles',[(r['status'],r['losses_on_still_exposed_edges']) for r in singles],'min',minimum,flush=True)
(here/'fork24-kinds.json').write_text(json.dumps(out,default=int))
