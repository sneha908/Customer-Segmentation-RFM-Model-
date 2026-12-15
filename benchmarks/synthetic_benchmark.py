import csv
import random
from datetime import date,timedelta
from pathlib import Path
from collections import defaultdict,Counter
p=Path(__file__).resolve().parent
rng=random.Random(42); as_of=date(2026,1,1)
rows=[(i+1,rng.randrange(1,501),as_of-timedelta(days=rng.randrange(1,366)),rng.randrange(100,20000)) for i in range(5000)]
with (p/"synthetic_transactions.csv").open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["transaction_id","customer_id","invoice_date","amount_cents"]); w.writerows(rows)
groups=defaultdict(list)
for _,cid,d,a in rows: groups[cid].append((d,a))
rfm=[(cid,(as_of-max(d for d,a in items)).days,len(items),sum(a for d,a in items)) for cid,items in groups.items()]
def scores(index,reverse=False):
    ordered=sorted(rfm,key=lambda r:r[index],reverse=reverse)
    return {r[0]:1+min(4,i*5//len(ordered)) for i,r in enumerate(ordered)}
r,f,m=scores(1,True),scores(2),scores(3)
counts=Counter()
with (p/"rfm_segments.csv").open("w",newline="") as out:
    w=csv.writer(out); w.writerow(["customer_id","recency","frequency","monetary_cents","r_score","f_score","m_score","segment"])
    for cid,rec,freq,amt in rfm:
        rs,fs,ms=r[cid],f[cid],m[cid]
        seg="Champions" if min(rs,fs,ms)>=4 else "Loyal" if fs>=4 else "Potential loyalists" if rs>=4 else "At risk" if rs<=2 and ms>=3 else "Other"
        counts[seg]+=1; w.writerow([cid,rec,freq,amt,rs,fs,ms,seg])
assert sum(counts.values())==len(groups)
print(dict(transactions=len(rows),customers=len(groups),segments=dict(counts)))
