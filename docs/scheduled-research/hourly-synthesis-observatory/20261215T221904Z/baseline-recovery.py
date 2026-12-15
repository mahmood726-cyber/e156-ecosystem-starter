import csv, pathlib, numpy as np
from scipy.stats import chi2,norm
from scipy.optimize import minimize_scalar
rows=list(csv.DictReader((pathlib.Path(__file__).parent/'rows-v1.csv').open()))
nodes=['Upper','Lower','Combo','Oral','STD','AUTO']
X=np.array([[int(r['a']==n)-int(r['b']==n) for n in nodes] for r in rows],float)
e,n,f,m=np.array([[int(r[k]) for k in ('ea','na','eb','nb')] for r in rows]).T
y=np.log((e/n)/(f/m));v=1/e-1/n+1/f-1/m
def fit(t):
 w=1/(v+t); W=np.diag(w); A=X*np.sqrt(w[:,None]); z=y*np.sqrt(w)
 V=np.linalg.inv(X.T@W@X); beta=V@X.T@W@y
 assert np.allclose(beta,np.linalg.lstsq(A,z,rcond=None)[0],rtol=0,atol=1e-8)
 q=float(np.sum(w*(y-X@beta)**2)); P=W-W@X@V@X.T@W
 return beta,V,q,np.trace(P),.5*(np.log(v+t).sum()+np.linalg.slogdet(X.T@W@X)[1]+q)
_,_,q,tr,_=fit(0); df=len(rows)-len(nodes); dl=max(0,(q-df)/tr)
grid=np.r_[0,np.geomspace(1e-10,100,501)]
i=int(np.argmin([fit(t)[4] for t in grid]))
if i==len(grid)-1: raise ValueError("REML grid upper boundary")
reml=0 if i==0 else minimize_scalar(lambda t:fit(t)[4],bounds=(grid[i-1],grid[i+1]),method='bounded').x
print('n,events,Q,df,P,DL,REML',sum(n+m),sum(e+f),q,df,chi2.sf(q,df),dl,reml)
beta,V,*_=fit(dl)
for a,b in [('Lower','Placebo'),('Oral','Placebo'),('Upper','Lower'),('Lower','STD')]:
 c=np.array([int(a==n)-int(b==n) for n in nodes]); z=c@beta; s=np.sqrt(c@V@c)
 print(a,b,np.exp([z,z-norm.ppf(.975)*s,z+norm.ppf(.975)*s]))
