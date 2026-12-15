# Independent descriptive single-trial calculations; not an AllMeta run or pooled correction.
import csv, math
from pathlib import Path
p=Path(__file__).with_name('phase3-severe-malaria-v04.csv')
for r in csv.DictReader(p.open()):
 a,n,b,m=[int(r[k]) for k in ('events','n','control_events','control_n')]
 rr=(a/n)/(b/m); se=math.sqrt(1/a-1/n+1/b-1/m)
 rd=a/n-b/m; sd=math.sqrt(a/n*(1-a/n)/n+b/m*(1-b/m)/m)
 vals=[rr,math.exp(math.log(rr)-1.96*se),math.exp(math.log(rr)+1.96*se),1000*rd,1000*(rd-1.96*sd),1000*(rd+1.96*sd)]
 for key,v in zip(('RR','RR_low','RR_high','RD_per1000','RD_low','RD_high'),vals): assert math.isclose(float(r[key]),v,rel_tol=1e-10,abs_tol=1e-10)
 print(r['arm'],*[round(v,5) for v in vals])
# enumerate integer counts consistent with published rounding (one decimal percent)
for n,pct in [(2976,24.2),(2972,25.3),(2974,28.4),(5949,18.6),(2974,22.7)]:
 print(n,pct,[a for a in range(n+1) if pct-.05 <= 100*a/n < pct+.05])
