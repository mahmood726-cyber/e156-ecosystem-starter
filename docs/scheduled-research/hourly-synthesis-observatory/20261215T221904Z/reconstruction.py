# Reconstructed executable from the prior v1/v2 and v3 working scripts.
import csv,json,copy,pathlib
import numpy as np,scipy
from scipy.stats import norm,chi2
from scipy.optimize import minimize_scalar
p=pathlib.Path(__file__).parent
rows=list(csv.DictReader((p/'rows-v1.csv').open()))
for r in rows:
 for k in ['ea','na','eb','nb','week']: r[k]=int(r[k])
order=['Upper','Lower','Combo','Oral','STD','AUTO','Placebo']
comps=[('Lower','Placebo'),('Oral','Placebo'),('Upper','Lower'),('Lower','STD')]
def fit(rr,method='DL'):
 nodes=[n for n in order if any(n in (r['a'],r['b']) for r in rr)]; cols=[n for n in nodes if n!='Placebo']
 X=np.array([[int(r['a']==n)-int(r['b']==n) for n in cols] for r in rr],float)
 y=np.array([np.log((r['ea']/r['na'])/(r['eb']/r['nb'])) for r in rr]); v=np.array([1/r['ea']-1/r['na']+1/r['eb']-1/r['nb'] for r in rr]); df=len(rr)-len(cols)
 def calc(t):
  w=1/(v+t); W=np.diag(w); A=X*np.sqrt(w[:,None]); z=y*np.sqrt(w); V=np.linalg.inv(X.T@W@X); beta=V@X.T@W@y
  assert np.allclose(beta,np.linalg.lstsq(A,z,rcond=None)[0],rtol=0,atol=1e-8)
  Q=float(np.sum(w*(y-X@beta)**2)); P=W-W@X@V@X.T@W
  nll=.5*(np.log(v+t).sum()+np.linalg.slogdet(X.T@W@X)[1]+Q)
  return beta,V,Q,float(np.trace(P)),float(nll),float(.5*(np.trace(P)-y@P@P@y))
 _,_,q0,tr,_,_=calc(0); dl=max(0,(q0-df)/tr) if df>0 else None
 grid=np.r_[0,np.geomspace(1e-10,100,501)]; vals=np.array([calc(t)[4] for t in grid]); idx=int(vals.argmin())
 if idx==0: reml=0.
 elif idx==len(grid)-1: raise ValueError('REML optimum at upper boundary')
 else:
  opt=minimize_scalar(lambda t:calc(t)[4],bounds=(grid[idx-1],grid[idx+1]),method='bounded',options={'xatol':1e-13}); reml=float(opt.x) if opt.fun<vals[0] else 0.
 tau=dl if method=='DL' else reml
 if tau is None: raise ValueError('No residual df')
 beta,V,q,_,_,_=calc(tau)
 def cvec(a,b): return np.array([int(a==n)-int(b==n) for n in cols])
 def contrast(a,b):
  if not all(n in nodes for n in (a,b)): return None
  c=cvec(a,b); m=c@beta; se=np.sqrt(c@V@c); return np.exp([m,m-norm.ppf(.975)*se,m+norm.ppf(.975)*se]).tolist()
 league=[dict(a=a,b=b,estimate=contrast(a,b)) for i,a in enumerate(nodes) for b in nodes[:i]]
 rank=[sum(norm.cdf((cvec(a,b)@beta)/np.sqrt(cvec(a,b)@V@cvec(a,b))) for b in nodes if b!=a)/(len(nodes)-1)*100 for a in nodes]
 return dict(n=sum(r['na']+r['nb'] for r in rr),k=len(rr),nodes=nodes,Q0=q0,df=df,Q_P=float(chi2.sf(q0,df)),DL_trace=tr,DL_tau2=dl,REML_tau2=reml,REML_boundary_derivative=calc(0)[5],method=method,estimates=[contrast(a,b) for a,b in comps],league=league,analytic_SUCRA=rank)
base=[[2.58,1.43,4.66],[2.93,1.29,6.65],[.36,.16,.80],[1.80,.97,3.36]]
def drop(*trials): return [r for r in rows if r['trial'] not in trials]
def edit(trial,**fields):
 rr=copy.deepcopy(rows); next(r for r in rr if r['trial']==trial).update(fields); return rr
scenarios=[('primary',rows,'DL',base),('REML',rows,'REML',base),('exclude Fang',drop('Fang 2021'),'DL',[*base[:3],[1.83,.23,14.56]]),('exclude Smith',drop('Smith 2022'),'DL',[[2.57,1.39,4.73],*base[1:]]),('exclude Gogokhia',drop('Gogokhia 2025'),'DL',[[2.52,1.36,4.68],*base[1:]]),('exclude high-risk',drop('Deng 2020','Chen 2020','Fang 2021'),'DL',[*base[:2],[.37,.15,.91],None]),('nominal 6-8 weeks',[r for r in rows if 6<=r['week']<=8],'DL',[[2.57,1.39,4.73],base[1],[.37,.15,.91],base[3]]),('Quraishi missing=non-remission',edit('Quraishi 2026',na=16,nb=14),'DL',[*base[:2],[.30,.13,.67],base[3]]),('Gogokhia partial-Mayo',edit('Gogokhia 2025',nb=9),'DL',[[2.56,1.42,4.62],*base[1:]]),('clinical or steroid-free',drop('Fang 2021','Moayyedi 2015'),'DL',[[2.33,1.22,4.44],base[1],base[2],[1.83,.23,14.56]]),('clinical only',drop('Fang 2021','Moayyedi 2015','Haifer 2022','Paramsothy 2017'),'DL',[[3.09,.64,14.90],None,base[2],[1.83,.23,14.56]])]
out=[]
for label,rr,method,expected in scenarios:
 r=fit(rr,method);r['scenario']=label;r['published']=expected;r['matches']=[(x is None and z is None) or (x is not None and z is not None and all(round(i,2)==j for i,j in zip(x,z))) for x,z in zip(r['estimates'],expected)];out.append(r)
loo=[dict(omitted=r['trial'],result=fit(drop(r['trial']))) for r in rows]
print(json.dumps(dict(versions={'numpy':np.__version__,'scipy':scipy.__version__},comparisons=comps,scenarios=out,leave_one_out=loo,unreproduced=['Rossen week-12 clinical','three stricter joint endpoints'],limitations='Unverified Table 2 data; endpoint category membership inferred from definitions; independent code, not AllMeta or netmeta; no source-reconciled model or clinical inference.'),indent=2))
