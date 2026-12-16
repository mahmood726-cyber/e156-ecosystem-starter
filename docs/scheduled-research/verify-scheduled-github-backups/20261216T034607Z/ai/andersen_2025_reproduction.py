"""Independent reproduction of Termannsen et al Fig 2 from displayed MD/SE (not AI output)."""
import csv, math
from pathlib import Path
import numpy as np
from scipy.stats import binomtest
p=Path(__file__).with_name('andersen_2025_figure2.csv')
rows=list(csv.DictReader(p.open()))
x=np.array([float(r['MD_kg']) for r in rows]);s=np.array([float(r['SE_kg']) for r in rows])
def pool(y,s):
 v=s*s; w=1/v; Q=np.sum(w*(y-np.sum(w*y)/np.sum(w))**2); df=len(y)-1
 tau2=max(0,(Q-df)/(sum(w)-sum(w*w)/sum(w))); w=1/(v+tau2); m=np.sum(w*y)/np.sum(w); se=sum(w)**-.5
 return dict(Q=Q,tau2=tau2,I2=max(0,(Q-df)/Q)*100,MD=m,CI=(m-1.96*se,m+1.96*se),weights=100*w/sum(w))
for label,sl in [('overall',slice(None)),('habitual',slice(0,3)),('active',slice(3,None))]: print(label,pool(x[sl],s[sl]))
for name,tp,fp,fn,complete in [('Elicit',83,7,0,80),('ChatGPT',80,8,2,76)]:
 print(name,'precision',tp/(tp+fp),'recall under literal labels',tp/(tp+fn),'acceptable/90',tp/90,'complete/90',complete/90)
print('exact McNemar p',binomtest(10,16,.5).pvalue)
print('Barnard all-person change SE, rounded SDs',math.sqrt(4.4**2/49+4.4**2/50))
print('Barnard subgroup difference (not substitution)',-6.5-(-3.1))
print('Barnard full CI-width SE',3.5/3.92)
ss=s.copy();ss[8]=3.5/3.92;print('sensitivity alternate SE',pool(x,ss))
