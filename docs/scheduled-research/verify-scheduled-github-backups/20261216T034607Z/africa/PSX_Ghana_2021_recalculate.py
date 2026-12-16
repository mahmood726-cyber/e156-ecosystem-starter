"""Independent DL logit audit of Atibila et al Fig 3, doi:10.1186/s13643-021-01770-x.
Fractional events faithfully transcribed, not claimed to be observed counts.
"""
import csv, math
from pathlib import Path
rows=list(csv.DictReader(Path(__file__).with_name('PSX_Ghana_2021_figure3.csv').open()))
def logit(p): return math.log(p/(1-p))
def expit(x): return 1/(1+math.exp(-x))
def fit(exclude=False,ci=False):
    ys=[]; vs=[]
    for r in rows:
        if exclude and r['study']=='Nuertey 2017': continue
        n=float(r['total']); x=float(r['displayed_events']); p=x/n
        y=logit(p); v=1/x+1/(n-x)
        if ci and r['study']=='Minicuci 2014': y=logit(.511); v=((logit(.534)-logit(.489))/3.92)**2
        ys.append(y); vs.append(v)
    w=[1/v for v in vs]; sw=sum(w); m=sum(a*b for a,b in zip(w,ys))/sw
    q=sum(a*(b-m)**2 for a,b in zip(w,ys)); tau=max(0,(q-len(ys)+1)/(sw-sum(a*a for a in w)/sw))
    w=[1/(v+tau) for v in vs]; m=sum(a*b for a,b in zip(w,ys))/sum(w); se=1/math.sqrt(sum(w))
    return [100*expit(t) for t in (m,m-1.96*se,m+1.96*se)],tau
if __name__=='__main__':
    for e,c in [(False,False),(True,False),(False,True),(True,True)]: print(e,c,fit(e,c))
