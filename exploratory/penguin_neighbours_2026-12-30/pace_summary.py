import csv,json
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.stats import rankdata
here=Path(__file__).resolve().parent
rows=[json.loads((here/f'pace-{i:02}.json').read_text()) for i in range(48)]
modes=['full','half','reverse']
with (here/'pace-table.csv').open('w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['fork','width','schedule','outcome','completed_batches','total_new_tiles','radius1','radius2','radius3'])
    for r in rows:
        for m in modes:
            a=r[m]
            out.writerow([r['seed'],r['width'],m,a['status'],a['steps'],a['total'],*a['near']])
rng=np.random.default_rng(892)
for m in modes:
    d=[r for r in rows if r[m]['status']!='choice required']
    print(m,'outcomes',Counter(r[m]['status'] for r in rows))
    g=[r for r in d if r['width']>=6]
    x=np.array([r['width'] for r in g])
    for typ in ['steps','near']:
        y=np.array([r[m]['steps'] if typ=='steps' else r[m]['near'][1] for r in g])
        def rho(a,b):
            return np.corrcoef(rankdata(a),rankdata(b))[0,1]
        boot=[rho(x[k],y[k]) for k in rng.integers(0,len(x),(2000,len(x))) if len(set(x[k]))>1 and len(set(y[k]))>1]
        print('deep',typ,len(x),rho(x,y),np.quantile(boot,[.025,.975]))
    if m=='full':continue
    for active in (False,True):
        g=[r for r in d if r['full']['status']!='choice required' and (not active or r['full']['steps']>0)]
        for col in ['steps',0,1,2]:
            get=lambda a:a['steps'] if col=='steps' else a['near'][col]
            a=np.array([get(r['full']) for r in g]); b=np.array([get(r[m]) for r in g])
            delta=b-a
            print('active',active,col,len(g),'medians',np.median(a),np.median(b),'paired delta,abs',np.median(delta),np.median(abs(delta)),'range',min(delta),max(delta),'lower equal higher',sum(delta<0),sum(delta==0),sum(delta>0))
