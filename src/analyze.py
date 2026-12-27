from pathlib import Path
import csv,re,json,duckdb,pandas as pd
from decimal import Decimal
root=Path(__file__).resolve().parents[1]
out=root/'results'
with (root/'cards.csv').open(encoding='utf-8-sig') as f:
 header,*rows=csv.reader(f)
assert 'Total Purchase Volume' in header[31] and 'Number of Accounts' in header[2]
assert all(s in header[i] for i,s in enumerate(['< 660','660-719','>= 720'],32))
def number(v):
 x=Decimal(v.replace('$','').replace(',',''))*100
 assert x==int(x) and x>0
 return int(x)
data=[]
for row in rows:
 if not re.fullmatch(r'\d{4}Q[1-4]',row[0]):
  assert not any(row[1:])
  continue
 data.append([row[0]]+[number(row[i]) for i in [31,2,32,33,34]])
assert [r[0] for r in data]==list(pd.period_range('2012Q3','2026Q2',freq='Q').astype(str))
clean=pd.DataFrame(data,columns='period volume accounts low_band mid_band high_band'.split())
db=duckdb.connect()
db.register('clean',clean)
a=db.sql((root/'sql/spending.sql').read_text()).df()
b=a.iloc[4:].copy()
assert (b.prev_volume.values==clean.volume.values[:-4]).all()
assert (b.count_bn+b.intensity_bn-(b.volume-b.prev_volume)/100).abs().max()<.00011
assert ((clean.volume.pct_change(4)*100-b.growth_pct).dropna().abs()<.000051).all()
a.to_csv(out/'history.csv',index=False)
b.iloc[:,:13].to_csv(out/'model.csv',index=False)
print(b.tail(1).to_string(index=False))
print(a.query('volume>=100000').period.tolist())
tpl=root/'src/view.html'
if tpl.exists():(root/'Dashboard.html').write_text(tpl.read_text(encoding='utf8').replace('DATA_JSON',a.to_json(orient='records')),encoding='utf8')
s="""WITH cards(period,vol,accts) AS (SELECT * FROM VALUES
"""+',\n'.join(f"('{p}',{v},{n})" for p,v,n,*_ in data)+"""
), pairs AS (SELECT *,lag(vol,4) over(order by period) AS pv,lag(accts,4) over(order by period) AS pa FROM cards)
SELECT period,vol/100.0 AS purchases_bn,accts/100.0 AS accounts_m,
round(100.0*(vol-pv)/pv,2) AS yoy_pct,
round((accts-pa)*pv/pa/100,2) AS count_bn,
round((vol-1.0*accts*pv/pa)/100,2) AS intensity_bn,
count(*) over() AS comparisons
FROM pairs WHERE pv IS NOT NULL ORDER BY period DESC LIMIT 4;"""
(root/'sql/snowflake.sql').write_text(s)
print(db.sql(s).df())

