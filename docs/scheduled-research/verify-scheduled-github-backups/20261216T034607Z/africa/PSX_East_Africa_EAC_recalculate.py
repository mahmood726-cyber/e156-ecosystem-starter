"""Independent DL raw-proportion sensitivity, not original Stata code or AllMeta."""
import csv, math
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name('PSX_East_Africa_EAC_table1.csv').open()))
def dl(rows):
    p=[int(r['events'])/int(r['total']) for r in rows]
    v=[a*(1-a)/int(r['total']) for a,r in zip(p,rows)]
    w=[1/a for a in v]; sw=sum(w)
    m=sum(a*b for a,b in zip(w,p))/sw
    q=sum(a*(b-m)**2 for a,b in zip(w,p)); df=len(p)-1
    tau=max(0,(q-df)/(sw-sum(a*a for a in w)/sw))
    w=[1/(a+tau) for a in v]; m=sum(a*b for a,b in zip(w,p))/sum(w); se=1/math.sqrt(sum(w))
    return [round(100*a,3) for a in (m,m-1.96*se,m+1.96*se,max(0,1-df/q))]
if __name__=='__main__':
    print('Table 1 totals:',sum(int(r['total']) for r in rows),sum(int(r['events']) for r in rows))
    print('All rows: pooled %, lower, upper, I2:',dl(rows))
    print('Omit Kikaire:',dl([r for r in rows if r['study']!='Kikaire']))
