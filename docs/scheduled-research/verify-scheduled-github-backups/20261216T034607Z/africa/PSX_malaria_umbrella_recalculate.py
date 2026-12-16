import csv, pathlib
import numpy as np
from scipy.optimize import minimize_scalar
with open(pathlib.Path(__file__).with_name('PSX_malaria_umbrella_inputs.csv')) as f:
    rows=list(csv.DictReader(f))
y=np.array([float(r['prevalence_percent']) for r in rows]); n=np.array([int(r['n']) for r in rows]); v=y*(100-y)/n

def reml(y,v):
    def calc(t):
        w=1/(v+t); m=np.dot(w,y)/sum(w)
        return w,m
    def loss(t):
        w,m=calc(t)
        return .5*(np.log(v+t).sum()+np.log(w.sum())+np.dot(w,(y-m)**2))
    t=minimize_scalar(loss,bounds=(0,10000),method='bounded').x
    if loss(0)<loss(t): t=0
    w,m=calc(t); s=np.sqrt(1/sum(w)); return [m,m-1.96*s,m+1.96*s,t]
print('Published-input reconstruction:',reml(y,v))
v2=v.copy()
for i,r in enumerate(rows):
    if r['source_ci_low']: v2[i]=((float(r['source_ci_high'])-float(r['source_ci_low']))/3.92)**2
print('Two source-interval substitutions:',reml(y,v2))
print('Omit two asymptomatic-only reviews (illustration):',reml(np.delete(y,[0,3]),np.delete(v,[0,3])))
print('Total review enrolment counts:',sum(n))
