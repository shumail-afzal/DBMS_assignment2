import csv,json,collections
from pathlib import Path
root=Path(__file__).resolve().parents[1]
a=list(csv.DictReader((root/'dataset/orders.csv').open())); b=[x for x in a if x['status']=='Delivered']; assert len({x['order_id'] for x in a})==len(a); assert all(int(x['order_amount'])>0 for x in a); assert all(bool(x['actual_days'])==(x['status']=='Delivered') for x in a)
status=collections.Counter(x['status'] for x in a); monthly=collections.Counter(); cat=collections.Counter(); city={}
for x in b:
 monthly[x['order_date'][:7]]+=int(x['order_amount']);cat[x['category']]+=int(x['order_amount']); c=city.setdefault(x['city'],[0,0]);c[0]+=1;c[1]+=int(int(x['actual_days'])>int(x['promised_days']))
result=dict(total=len(a),delivered=len(b),revenue=sum(cat.values()),status=dict(status),monthly=dict(sorted(monthly.items())),category=dict(cat),city={k:dict(delivered=v[0],late=v[1],late_pct=round(100*v[1]/v[0],2)) for k,v in city.items()});assert sum(monthly.values())==sum(cat.values());assert sum(status.values())==len(a);assert sum(v[0] for v in city.values())==len(b)
(root/'verification/results.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
