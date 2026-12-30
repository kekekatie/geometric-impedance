"""Summarize at the fork level. Report incomplete compulsory closures separately."""
import json
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
here=Path(__file__).resolve().parent
panel=[json.loads((here/f'panel-{i:02}.json').read_text()) for i in range(48)]
rows=[p for p in panel if p]
event=lambda a:a['status'] in ('blocked','incompatible compulsory batch')
events=[p for p in rows if event(p['wrong'][0])]
w=np.array([p['width'] for p in events])
b=np.array([p['wrong'][0]['batches'] for p in events])
def rho(x,y):
    return float(np.corrcoef(rankdata(x),rankdata(y))[0,1])
rng=np.random.default_rng(932); boot=[]
for _ in range(3000):
    k=rng.integers(0,len(b),len(b))
    if len(set(b[k]))>1 and len(set(w[k]))>1:boot.append(rho(w[k],b[k]))
summary=dict(selected=len(rows),wrong_status=dict(Counter(p['wrong'][0]['status'] for p in rows)),correct_status=dict(Counter(p['control']['status'] for p in rows)),widths=dict(Counter(map(int,w))),delays=dict(Counter(map(int,b))),rho_events=rho(w,b),bootstrap_interval=np.quantile(boot,[.025,.975]).tolist(),early_thresholds={})
for bound in (0,2,5):
    # No-guess closures which stall stay stalled under this scheduler.
    early=np.array([event(p['wrong'][0]) and p['wrong'][0]['batches']<=bound for p in rows])
    summary['early_thresholds'][bound]=dict(n=int(sum(early)),rho_width_detected=rho([p['width'] for p in rows],early) if len(set(early))>1 else None)
print(json.dumps(summary,indent=2))
(here/'fork-summary.json').write_text(json.dumps(summary,indent=2))
