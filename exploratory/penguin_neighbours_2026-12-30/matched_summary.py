"""Write one reproducible, minimum-cardinality matched comparison per fork."""
from pathlib import Path
import csv,json
from collections import Counter
here=Path(__file__).resolve().parent
rows=[];details=[]
for i in range(48):
    d=json.loads((here/f'match-{i:02}.json').read_text())
    wins=[r for r in d['tests'] if 'k' in r]
    category='already warned' if d['instant'] else 'no matched witness'
    entry=dict(fork=i,width=d['width'],original=d['original'],result=category)
    if wins:
        w=min(wins,key=lambda r:(r['k'],len(r['outside']),r['base_size']))
        entry.update(result='matched',nearby_each=w['k'],minimum_trigger=w['trigger_size'],common_outside=len(w['outside']),mode=w['mode'],base_size=w['base_size'],warning=w['status'])
        details.append(dict(fork=i,**w))
    rows.append(entry)
with (here/'matched-forks.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
    writer.writeheader();writer.writerows(rows)
(here/'matched-witnesses.json').write_text(json.dumps(details,indent=2))
print(Counter(r['result'] for r in rows),Counter((r.get('nearby_each'),r.get('minimum_trigger')) for r in rows if r['result']=='matched'))
print([(r['fork'],r.get('nearby_each'),r.get('common_outside'),r.get('base_size')) for r in rows if r['result']=='matched'])
