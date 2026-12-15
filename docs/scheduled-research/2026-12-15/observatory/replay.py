import csv, copy, numpy as np
from scipy.stats import norm, chi2
from scipy.optimize import minimize_scalar
rows=list(csv.DictReader(open('rows.csv')))
for r in rows:
    for k in ['ea','na','eb','nb','week']: r[k]=int(r[k])
order=['Upper','Lower','Combo','Oral','STD','AUTO','Placebo']
comps=[('Lower','Placebo'),('Oral','Placebo'),('Upper','Lower'),('Lower','STD')]
def fit(rr,method='DL'):
    nodes=[n for n in order if any(n in (r['a'],r['b']) for r in rr)]
    cols=[n for n in nodes if n!='Placebo']
    X=np.array([[int(r['a']==n)-int(r['b']==n) for n in cols] for r in rr],float)
    y=np.array([np.log((r['ea']/r['na'])/(r['eb']/r['nb'])) for r in rr])
    v=np.array([1/r['ea']-1/r['na']+1/r['eb']-1/r['nb'] for r in rr])
    df=len(rr)-len(cols)
    def calc(t):
        w=1/(v+t); W=np.diag(w); A=X*np.sqrt(w[:,None])
        V=np.linalg.inv(X.T@W@X); beta=V@X.T@W@y
        assert np.allclose(beta,np.linalg.lstsq(A,y*np.sqrt(w),rcond=None)[0],rtol=0,atol=1e-8)
        Q=float(np.sum(w*(y-X@beta)**2)); P=W-W@X@V@X.T@W
        nll=.5*(np.log(v+t).sum()+np.linalg.slogdet(X.T@W@X)[1]+Q)
        return beta,V,Q,np.trace(P),nll
    _,_,Q,tr,_=calc(0)
    dl=max(0,(Q-df)/tr)
    grid=np.r_[0,np.geomspace(1e-10,100,501)]
    vals=[calc(t)[4] for t in grid]; i=int(np.argmin(vals))
    if i==0: reml=0.
    elif i==len(grid)-1: raise ValueError('REML grid boundary')
    else:
        opt=minimize_scalar(lambda t:calc(t)[4],bounds=(grid[i-1],grid[i+1]),method='bounded')
        reml=opt.x if opt.fun<vals[0] else 0.
    beta,V,*_=calc(dl if method=='DL' else reml)
    def est(a,b):
        if not all(n in nodes for n in (a,b)): return None
        c=np.array([int(a==n)-int(b==n) for n in cols])
        m=c@beta; se=np.sqrt(c@V@c)
        return np.exp([m,m-norm.ppf(.975)*se,m+norm.ppf(.975)*se])
    return dl,reml,Q,df,chi2.sf(Q,df),[est(a,b) for a,b in comps]
def drop(*trials): return [r for r in rows if r['trial'] not in trials]
def edit(trial,**kw):
    rr=copy.deepcopy(rows);next(r for r in rr if r['trial']==trial).update(kw);return rr
for name,rr,method in [('primary',rows,'DL'),('REML',rows,'REML'),('exclude Fang',drop('Fang 2021'),'DL'),('exclude Smith',drop('Smith 2022'),'DL'),('exclude Gogokhia',drop('Gogokhia 2025'),'DL'),('exclude high-risk',drop('Deng 2020','Chen 2020','Fang 2021'),'DL'),('6-8 weeks',[r for r in rows if 6<=r['week']<=8],'DL'),('Quraishi missing nonremission',edit('Quraishi 2026',na=16,nb=14),'DL'),('Gogokhia partial Mayo',edit('Gogokhia 2025',nb=9),'DL')]:
    print(name,fit(rr,method))
