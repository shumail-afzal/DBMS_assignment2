import csv, random
from pathlib import Path
from datetime import date,timedelta
root=Path(__file__).resolve().parent
r=random.Random(42)
rows=[]
for i in range(600):
 d=date(2026,1,1)+timedelta(days=r.randrange(181)); city=r.choice(['Delhi','Mumbai','Bengaluru','Pune']); category=r.choice(['Electronics','Fashion','Home','Beauty']); status=r.choices(['Delivered','Cancelled'],[85,15])[0]; promised=r.randint(3,6); actual=max(1,promised+r.choice([-2,-1,0,0,1,2,3])) if status=='Delivered' else None
 rows.append(dict(order_id=i+1,order_date=d.isoformat(),city=city,category=category,order_amount=r.randint(3,50)*100,status=status,promised_days=promised,actual_days=actual))
with (root/'dataset/orders.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
