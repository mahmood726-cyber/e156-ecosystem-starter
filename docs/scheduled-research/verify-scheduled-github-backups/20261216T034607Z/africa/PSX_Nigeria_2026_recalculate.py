"""Independent approximate logit DL/Wald audit; rounded Figure 3 values, not raw author inputs."""
import csv, math
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name('PSX_Nigeria_2026_figure3.csv').open()))
def logit(p): return math.log(p/(1-p))
def expit(y): return 1/(1+math.exp(-y))
def fit(rows, fixed_tau2=None, substitute=False):
    y=[logit(float(r['prevalence_pct'])/100) for r in rows]
    v=[((logit(float(r['upper95_pct'])/100)-logit(float(r['lower95_pct'])/100))/3.92)**2 for r in rows]
    if substitute:
        i=next(i for i,r in enumerate(rows) if r['study'].startswith('Okubadejo')); y[i]=logit(1443/5074); v[i]=1/1443+1/(5074-1443)
    w=[1/x for x in v]; m=sum(a*b for a,b in zip(w,y))/sum(w)
    q=sum(a*(b-m)**2 for a,b in zip(w,y)); df=len(y)-1
    tau=max(0,(q-df)/(sum(w)-sum(a*a for a in w)/sum(w))) if fixed_tau2 is None else fixed_tau2
    w=[1/(x+tau) for x in v]; m=sum(a*b for a,b in zip(w,y))/sum(w); se=math.sqrt(1/sum(w))
    return [100*expit(x) for x in (m,m-1.96*se,m+1.96*se)],tau,q
if __name__=='__main__':
    print('Table 1 sum:',sum(int(r['n_reported']) for r in rows))
    for label,r in [('all',rows),('omit unresolved Okubadejo',[x for x in rows if not x['study'].startswith('Okubadejo')])]:
        print(label, 'DL',fit(r), 'fixed published tau2',fit(r,.367))

    print("illustrative JNC7 substitution",fit(rows,substitute=True))
