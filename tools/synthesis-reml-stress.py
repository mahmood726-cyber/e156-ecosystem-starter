"""Seeded synthetic regression comparison for Synthesis REML and interval routines.
Run: OPENBLAS_NUM_THREADS=1 python tools/synthesis-reml-stress.py
Requires numpy, scipy, statsmodels. No clinical records.
"""
import importlib.util
from pathlib import Path
import warnings
import numpy as np
from scipy.optimize import brentq
from statsmodels.stats.meta_analysis import combine_effects
import scipy, statsmodels

spec=importlib.util.spec_from_file_location("synthesis_reml", Path(__file__).with_name("synthesis-reml-checker.py"))
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def reference(y,v):
    scale=max(float(np.var(y)),float(np.max(v)))
    def score(u):
        w=1/(v+u*scale)
        mu=np.dot(w,y)/w.sum()
        return (np.sum(w*w*(y-mu)**2)-w.sum()+np.sum(w*w)/w.sum())*scale
    def objective(u):
        w=1/(v+u*scale)
        mu=np.dot(w,y)/w.sum()
        q=np.dot(w,(y-mu)**2)
        return .5*(np.log(v+u*scale).sum()+np.log(w.sum())+q)
    grid=np.r_[0.,np.geomspace(1e-12,1e5,601)]
    scores=[score(u) for u in grid]
    roots=[0.]
    for a,b,sa,sb in zip(grid[:-1],grid[1:],scores[:-1],scores[1:]):
        if sa*sb<0:
            roots.append(brentq(score,a,b,xtol=1e-14))
    return min(roots,key=objective)*scale

def run():
    rng=np.random.default_rng(156)
    diffs=[]; failures=[]; held=[]; boundary=0; dl_checks=0; dl_failures=[]
    for i in range(300):
        k=int(rng.integers(2,51))
        v=np.exp(rng.uniform(-8,2,k))
        y=rng.normal(0,np.sqrt(v+10**rng.uniform(-4,1)),k)
        try:
            a=module.reml(y,v)
        except RuntimeError:
            held.append(i)
            continue
        b=reference(y,v)
        boundary+=int(b==0)
        d=abs(a-b)/max(1,abs(b))
        diffs.append(float(d))
        if d>1e-6:
            failures.append((i,k,a,b,d))
        # statsmodels' unconstrained DL estimates can be negative. Exclude those
        # from conditional comparison rather than evaluating a different tau2.
        with warnings.catch_warnings():
            warnings.simplefilter("ignore",RuntimeWarning)
            sm=combine_effects(y,v,method_re="chi2")
        if sm.tau2>=0:
            result=module.intervals(y,v,sm.tau2)
            _,ci_re,_,_=sm.conf_int(use_t=False)
            _,_,_,ci_hkt=sm.conf_int(use_t=True)
            if not (np.allclose(result["wald"],ci_re,rtol=1e-9,atol=1e-10)
                    and np.allclose(result["hk"],ci_hkt,rtol=1e-9,atol=1e-10)):
                dl_failures.append(i)
            dl_checks+=1
    report=dict(numpy=np.__version__,scipy=scipy.__version__,statsmodels=statsmodels.__version__,
                cases=300,held=held,boundary=boundary,matched=len(diffs)-len(failures),
                max_scaled_diff=max(diffs,default=None),failures=failures,
                dl_compared=dl_checks,dl_failures=dl_failures)
    print(report)
    assert not (held or failures or dl_failures), "Inspect regression failures/holds"
    return report

if __name__=="__main__":
    run()
