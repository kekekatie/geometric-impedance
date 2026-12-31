import json
from pathlib import Path
from collections import Counter

here=Path(__file__).resolve().parent
rows=[r for f in sorted(here.glob("patch-*.json")) for r in json.loads(f.read_text())]
assert len(rows)==18 and len({(r["patch"],str(r["edge"])) for r in rows})==18
(here/"events.json").write_text(json.dumps(rows,separators=(",",":")))
lines=["# What became of the 18 open edges?",
       "",
       "Thirteen narrowed between rounds 30 and 70 and filled one round later. Each decisive tile shared exactly one endpoint with the marked edge. At that corner the eliminated option failed the vertex-star rule. Five edges still had two options at round 120. From rounds 25–120 their patches added 1,396 tiles (patch 1) and 943 (patch 8), with zero new arrivals within two side lengths of any of these five edges. No marked edge jammed.",
       "",
       "We replayed the eight original growth streams containing the 18 edges still exposed with two decorated tile options at round 24. The first watch marked 60 edges on ten seed patches before follow-up growth. In that watch 42 narrowed and were filled. For each survivor the replay verified its original two-option menu size, exposed status, absence of earlier changes and cumulative nearby-arrival count at round 24. The follow-up limit was round 120 or a scheduler stop. The clock counts ordinary patient-scheduler rounds from the end of the four warm-up rounds.",
       "",
       "Each row follows one original edge. Letters follow the survivor order in selected.json within each patch. The nearby column counts non-covering tiles within two side lengths of the edge midpoint, from round 25 through the decisive arrival inclusive (or through the stop for an unresolved edge).",
       "",
       "| Edge | First narrowing round | End / round | Nearby arrivals |",
       "|---|---:|---|---:|"]
counts=Counter()
for r in rows:
    i=r["patch"]
    label=f"{i}{chr(97+counts[i])}"
    counts[i]+=1
    ev=next(iter(r["events"]),{})
    lines.append(f"| {label} | {ev.get('step','—')} | {r['end']} / {r['end_step']} | {ev.get('nearby',r['nearby'])-r['near24']} |")
lines+=["","The audit log lists the arriving triangle, surviving and eliminated decorated candidates, shared edge endpoints and failed vertex-star checks. A vertex star is the arrangement of tile corners meeting at one vertex. The original and follow-up panels use one reference tiling, and edges on a patch share a growth history.",
        "", "From the repository root, with the engine dependencies installed, run:",
        "", "`python exploratory/edge_watch_followup/follow.py`", "",
        "Rebuild this table with `python exploratory/edge_watch_followup/report.py`. The engine is pinned at `84130b97f5044197392e72cd53e0e71f81b043f3`. Coordinates and original growth-stream identifiers are in [selected.json](selected.json). [Full event log](events.json)."]
(here/"HANDBACK.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
