"""Post hoc aggregate sensitivity. Python 3 with NumPy and SciPy. Run inside the data folder."""
import numpy as np, csv,json,scipy
from scipy.special import ndtr,softmax
from scipy.optimize import brentq
def bayes(y,v,prior,steps=6001):
    # Normal likelihood for log RRs. Integrate mu analytically, then tau by trapezoid.
    tau=np.linspace(0,8*prior,steps)
    var=v[None,:]+tau[:,None]**2
    V=1/(4+(1/var).sum(1))
    M=V*(y/var).sum(1)
    logp=.5*(np.log(V)-np.log(var).sum(1)-((y-M[:,None])**2/var).sum(1)-4*M*M-(tau/prior)**2)
    logp[[0,-1]]-=np.log(2)
    w=softmax(logp)
    def quantiles(s):
        return [np.exp(brentq(lambda z:w@ndtr((z-M)/s)-p,-12,12)) for p in (.5,.025,.975)]
    return dict(RR=quantiles(np.sqrt(V)),new_true_RR=quantiles(np.sqrt(V+tau**2)),prob_below_one=w@ndtr(-M/np.sqrt(V)))
def analyse(rows):
    a,n,b,m=np.array([list(map(int,x[2:6])) for x in rows]).T
    y=np.log((a/n)/(b/m));v=1/a-1/n+1/b-1/m
    def pool(t):
        w=1/(v+t)
        mu=w@y/w.sum()
        return mu,w@((y-mu)**2),w.sum()
    df=len(y)-1
    t=0 if pool(0)[1]<=df else brentq(lambda x:pool(x)[1]-df,0,100)
    mu,q,w=pool(t)
    loo={}
    for i,x in enumerate(rows):
        keep=np.arange(len(y))!=i
        loo[x[6]]=np.exp(np.average(y[keep],weights=1/v[keep]))
    out=dict(PM_tau2=t,PM_RR=np.exp(mu+np.array([0,-1.959964,1.959964])/np.sqrt(w)).tolist(),omit_one_common_IV=loo)
    for prior in (.1,.3):
        z=bayes(y,v,prior)
        assert np.max(np.abs(np.subtract(z['RR'],bayes(y,v,prior,3001)['RR'])))<1e-6
        out[str(prior)]=z
    return out
rows={}
for x in list(csv.reader(open('inputs.csv')))[1:]:
    if not x[0].startswith('Figure'):rows.setdefault(x[0],[]).append(x)
print(json.dumps(dict(numpy=np.__version__,scipy=scipy.__version__,models={k:analyse(r) for k,r in rows.items()}),indent=2))
