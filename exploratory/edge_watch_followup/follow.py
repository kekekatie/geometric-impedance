"""Set ENGINE_ROOT to the pinned repository checkout. Run python follow.py [patch IDs]."""
import csv
import json
import os
from pathlib import Path
import random
import sys

here = Path(__file__).resolve().parent
args = sys.argv[1:]
sys.argv = sys.argv[:1]
root = Path(os.environ.get("ENGINE_ROOT", ".")).resolve()
sys.path.insert(0, str(root / "exploratory/accretion_pilot/expansion_front_paper/paired-front"))
import paired_front as P
L, D = P.L, P.D

def key(e):
    return tuple(sorted(map(L.key,e[:2])))

def menu(p,e):
    return {D.dkey(t):t for t in D.candidates(p,*e[:3])}

def follow(i, rows):
    centre=complex(*rows[0]["centre"])
    p=L.Patch(L.seed_patch(centre,3*P.S))
    rng=random.Random(309200+i)
    for _ in range(4):
        assert P.SN.patient(p,rng)[0]!="JAM"
    obs=L.Patch(list(p.tris))
    rim={key(e):e for e in p.frontier()}
    def unpack(row):
        return tuple(map(tuple,row["edge"]))
    edges=[rim[unpack(r)] for r in rows]
    menus=[menu(obs,e) for e in edges]
    for m,r in zip(menus,rows):
        assert len(m)==2
        r.update(nearby=0,events=[],initial=sorted(m))
    for step in range(1,121):
        n=len(p.tris)
        status,_,_=P.SN.patient(p,rng)
        for seq,t in enumerate(p.tris[n:],1):
            obs.add(t)
            for j,(e,r) in enumerate(zip(edges,rows)):
                if "end" in r:
                    continue
                prev=menus[j]
                near=abs(P.cen(t)-(e[0]+e[1])/2)<=2*P.S+1e-9
                if len(obs.edges[frozenset(key(e))])==2:
                    assert D.dkey(t) in prev
                    r.update(end="placed",end_step=step,from_options=len(prev))
                    continue
                r["nearby"]+=int(near)
                # A distant placement cannot alter overlap or vertex stars.
                # Independently compare the entire exposed menu after every batch.
                if abs(P.cen(t)-(e[0]+e[1])/2)>8*P.S:
                    continue
                after=menu(obs,e)
                if set(prev)!=set(after):
                    shared=set(map(L.key,t[1:])) & set(key(e))
                    failed=[]
                    for k in sorted(prev.keys()-after.keys()):
                        failed.append([v for v,parts in L.corners([prev[k]]).items()
                                       if not obs.vertex_ok(v,parts)])
                    r["events"].append(dict(step=step,order=seq,near=near,nearby=r["nearby"],
                          arrival=D.dkey(t),shared=sorted(shared),lost=sorted(prev.keys()-after.keys()),
                          gained=sorted(after.keys()-prev.keys()),survivors=sorted(after),failed_stars=failed))
                menus[j]=after
                if not after:
                    r.update(end="local jam",end_step=step)
        for e,r,m in zip(edges,rows,menus):
            if "end" not in r:
                assert set(menu(p,e))==set(m)
            if step==24:
                assert "end" not in r and not r["events"] and r["nearby"]==r["near24"]
        if step==24:
            base_size=len(p.tris)
        if status=="JAM" or step==120:
            for r,m in zip(rows,menus):
                if "end" not in r:
                    r.update(end="jam elsewhere" if status=="JAM" else "horizon",
                             end_step=step,remaining=len(m),patch_growth=len(p.tris)-base_size)
        if all("end" in r for r in rows):
            break
    (here/f"patch-{i}.json").write_text(json.dumps(rows,indent=2))
    print(i,[(r["end"],r["end_step"]) for r in rows],flush=True)

records=json.loads((here/"selected.json").read_text())
for i in (map(int,args) if args else sorted({r["patch"] for r in records})):
    follow(i,[r for r in records if r["patch"]==i])
