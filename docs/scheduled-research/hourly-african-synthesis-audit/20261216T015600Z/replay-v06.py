"""HOLD: independent replay of published inputs, not primary-verified.
Usage: python replay-v06.py PATH_TO_FOREST_V02_CSV
"""
import sys,csv
import numpy as np
from scipy import stats
rows=list(csv.DictReader(open(sys.argv[1])))
def ft(x,n):
    y=np.arcsin(np.sqrt(x/(n+1)))+np.arcsin(np.sqrt((x+1)/(n+1)))
    v=1/(n+.5); w=1/v; mu=np.sum(w*y)/sum(w); q=sum(w*(y-mu)**2)
    tau=max(0,(q-len(x)+1)/(sum(w)-sum(w*w)/sum(w)))
    w=1/(v+tau); mu=sum(w*y)/sum(w); se=np.sqrt(1/sum(w)); h=len(n)/sum(1/n)
    def inv(t):
        s=np.sin(t); return (1-np.sign(np.cos(t))*np.sqrt(max(0,1-(s+(s-1/s)/h)**2)))/2
    ts=[mu,mu-1.95996398454*se,mu+1.95996398454*se]
    return {"harmonic_inverse":[float(100*inv(t)) for t in ts],"simple_inverse":[float(100*np.sin(t/2)**2) for t in ts],"Q":float(q),"tau2":float(tau)}
for outcome in dict.fromkeys(r['outcome'] for r in rows):
    rr=[r for r in rows if r['outcome']==outcome]; print(outcome,len(rr))
    for k,l in [('a','n'),('b','m')]:
        x,n=[np.array([int(r[f]) for r in rr],dtype=float) for f in (k,l)]
        print(k,int(sum(n)),ft(x,n))
rr=[r for r in rows if r['outcome']=='SAE']; a,n,b,m=[np.array([int(r[f]) for r in rr],dtype=float) for f in ['a','n','b','m']]
y=np.log(a/n/(b/m)); se=np.sqrt(1/a-1/n+1/b-1/m)
for label,eff,s in [('log RR',y,se),('raw RR delta',np.exp(y),np.exp(y)*se),('raw RR logSE diagnostic',np.exp(y),se)]:
    r=stats.linregress(1/s,eff/s); df=len(s)-2; t=r.intercept/r.intercept_stderr; ci=stats.t.ppf(.975,df)*r.intercept_stderr
    print(label,r.intercept,r.intercept-ci,r.intercept+ci,2*stats.t.sf(abs(t),df))
