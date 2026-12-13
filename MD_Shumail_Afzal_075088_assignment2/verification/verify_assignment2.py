from pathlib import Path
import csv,json,datetime,statistics
p=Path(__file__).resolve().parents[1]
a=list(csv.DictReader((p/'dataset/orders.csv').open())); b=[x for x in a if x['status']=='Delivered']; c=[x for x in a if x['status']=='Cancelled']; amt=lambda x:int(x['order_amount']); late=lambda x:int(x['actual_days'])>int(x['promised_days'])
assert len({x['order_id'] for x in a})==len(a)
assert all(datetime.date.fromisoformat(x['order_date']) and amt(x)>0 and x['city'] in ['Delhi','Mumbai','Bengaluru','Pune'] and x['category'] in ['Electronics','Fashion','Home','Beauty'] and x['status'] in ['Delivered','Cancelled'] and 3<=int(x['promised_days'])<=6 and (1<=int(x['actual_days'])<=9 if x['status']=='Delivered' else not x['actual_days']) for x in a)
city=[]; cat=[]; month=[]
for k in sorted({x['city'] for x in a}):
 g=[x for x in b if x['city']==k]; l=sum(map(late,g)); city.append(dict(_id=k,delivered=len(g),late=l,late_pct=100*l/len(g),avg_days=statistics.mean(int(x['actual_days']) for x in g)))
city.sort(key=lambda x:-x['late_pct'])
for k in sorted({x['category'] for x in a}):
 g=[x for x in a if x['category']==k]; d=[x for x in g if x['status']=='Delivered']; z=[x for x in g if x['status']=='Cancelled']; cat.append(dict(_id=k,orders=len(g),delivered=len(d),cancelled=len(z),cancel_pct=100*len(z)/len(g),revenue=sum(map(amt,d)),cancelled_value=sum(map(amt,z))))
cat.sort(key=lambda x:-x['revenue'])
for k in sorted({x['order_date'][:7] for x in a}):
 g=[x for x in b if x['order_date'].startswith(k)]; month.append(dict(_id=k,revenue=sum(map(amt,g))))
r=dict(total=len(a),delivered=len(b),cancelled=len(c),late=sum(map(late,b)),revenue=sum(map(amt,b)),cancelled_value=sum(map(amt,c)),city_delay=city,category_performance=cat,monthly_sales=month)
assert sum(x['revenue'] for x in cat)==sum(x['revenue'] for x in month)==r['revenue']; assert sum(x['cancelled_value'] for x in cat)==r['cancelled_value']; assert sum(x['delivered'] for x in city)==len(b); assert sum(x['late'] for x in city)==r['late']; assert sum(x['orders'] for x in cat)==len(a)
expected=json.loads((p/'verification/expected_results.json').read_text()); assert r==expected; print(json.dumps(r,indent=2)); print('PASS: validation and reconciliation')
