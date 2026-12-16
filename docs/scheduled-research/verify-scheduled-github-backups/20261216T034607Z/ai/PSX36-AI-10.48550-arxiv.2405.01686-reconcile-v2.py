"""Independent arithmetic, not AllMeta. 2026-12-15; reference rows frozen from Figure 2 v1."""
import math, json
from statsmodels.stats.contingency_tables import StratifiedTable
import numpy as np
rows=[(285,2743,289,2708),(3,193,4,200),(59,541,77,521),(22,158,10,78)]
def iv(rows, measure):
    ys=[]; vs=[]
    for a,n,c,m in rows:
        if measure=='RR': y=math.log((a/n)/(c/m)); v=1/a-1/n+1/c-1/m
        else: y=math.log(a*(m-c)/((n-a)*c)); v=1/a+1/(n-a)+1/c+1/(m-c)
        ys.append(y); vs.append(v)
    w=[1/v for v in vs]; mu=sum(x*y for x,y in zip(w,ys))/sum(w)
    q=sum(x*(y-mu)**2 for x,y in zip(w,ys)); df=len(rows)-1
    tau=max(0,(q-df)/(sum(w)-sum(x*x for x in w)/sum(w)))
    se=1/math.sqrt(sum(w)); return {'estimate':math.exp(mu),'CI':[math.exp(mu-1.96*se),math.exp(mu+1.96*se)],'Q':q,'DL_tau2':tau,'weights_pct':[100*x/sum(w) for x in w]}
def mh_rr(rows):
    r=sum(a*m/(n+m) for a,n,c,m in rows); s=sum(c*n/(n+m) for a,n,c,m in rows)
    v=sum((n*m*(a+c)-a*c*(n+m))/(n+m)**2 for a,n,c,m in rows)/(r*s)
    y=math.log(r/s); se=math.sqrt(v)
    return {'estimate':r/s,'CI':[math.exp(y-1.96*se),math.exp(y+1.96*se)]}
result={'reference_N':sum(n+m for a,n,c,m in rows),'RR_IV':iv(rows,'RR'),'RR_MH':mh_rr(rows),'OR_IV':iv(rows,'OR')}
# Independent statsmodels cross-check of reference MH RR; arrange event/non-event by arm.
t=np.stack([np.array([[a,n-a],[c,m-c]]) for a,n,c,m in rows],axis=2)
s=StratifiedTable(t)
assert abs(s.riskratio_pooled-result['RR_MH']['estimate'])<1e-12
result['MH_RR_statsmodels_point_check']=True
# Not a clinical updated analysis. Illustrative alternative arm definitions only.
result['alternative_spinner_arms']={name:iv([rows[0],r,*rows[2:]],'OR') for name,r in [('five_day_FAS',(2,191,4,200)),('both_treated_FAS',(5,384,4,200))]}
print(json.dumps(result,indent=2))
