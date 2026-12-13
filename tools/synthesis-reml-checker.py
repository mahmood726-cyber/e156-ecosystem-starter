"""Experimental univariate normal-normal meta-analysis reference.
Independent effects on a common additive scale; no multilevel or multivariate models.
REML is numerical profile minimization, not a proof of global optimality.
"""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import t, norm

def _inputs(y, v):
    y, v = np.asarray(y, dtype=float), np.asarray(v, dtype=float)
    if y.ndim != 1 or y.shape != v.shape or len(y) < 2 or not np.all(np.isfinite(y)) or not np.all(np.isfinite(v)) or np.any(v <= 0):
        raise ValueError('Require at least two finite independent effects with positive variances')
    return y, v

def _fit(y, v, tau2):
    w = 1/(v+tau2)
    sw = w.sum()
    mu = np.dot(w, y)/sw
    q = np.dot(w, (y-mu)**2)
    return mu, 1/sw, q, w

def reml(y, v):
    y, v = _inputs(y, v)
    scale = max(float(np.var(y)), float(np.max(v)))
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError('Invalid numerical scale')
    def objective(u):
        tau2 = u*scale
        _, _, q, w = _fit(y,v,tau2)
        return .5*(np.log(v+tau2).sum()+np.log(w.sum())+q)
    # Scan a broad log grid; refine each sampled local minimum. Boundary included.
    grid = np.r_[0., np.geomspace(1e-10, 1e5, 301)]
    vals = np.array([objective(u) for u in grid])
    if not np.all(np.isfinite(vals)) or vals[-1] <= vals[-2]:
        raise RuntimeError('HOLD: profile search range or numerical failure')
    candidates = [(vals[0],0.)]
    for j in range(1,len(grid)-1):
        if vals[j] <= vals[j-1] and vals[j] <= vals[j+1]:
            fit = minimize_scalar(objective,bounds=(grid[j-1],grid[j+1]),method='bounded',options={'xatol':1e-12})
            if not fit.success:
                raise RuntimeError('HOLD: profile minimization failed')
            candidates.append((fit.fun,fit.x))
    _, u = min(candidates)
    return float(u*scale)

def intervals(y,v,tau2,alpha=.05):
    y,v = _inputs(y,v)
    if not np.isfinite(tau2) or tau2 < 0 or not 0 < alpha < 1:
        raise ValueError('Invalid tau2 or alpha')
    k=len(y)
    mu,var,q,w=_fit(y,v,tau2)
    h=q/(k-1)
    z=norm.ppf(1-alpha/2)
    tc=t.ppf(1-alpha/2,k-1)
    def ci(critical,variance):
        width=critical*np.sqrt(variance)
        return [float(mu-width),float(mu+width)]
    # Explicit classic t(k-2) prediction interval using conventional mean variance.
    pi=None if k<3 else ci(t.ppf(1-alpha/2,k-2),tau2+var)
    return dict(estimate=float(mu),tau2=float(tau2),q_scale=float(h),wald=ci(z,var),hk=ci(tc,h*var),modified_hk=ci(tc,max(1,h)*var),prediction_t_k_minus_2=pi,weights=(w/w.sum()).tolist())

if __name__ == '__main__':
    from scipy.optimize import brentq
    from statsmodels.stats.meta_analysis import combine_effects
    cases=[([-.4,-.9,.2,.7],[.04,.08,.03,.12]),([.2,.2,.2],[.1,.2,.3]),([-.2,.3],[.04,.05]),([-.8,.1,.3,.9],[.001,.03,.2,1.])]
    checked=0
    for y,v in cases:
        y=np.array(y);v=np.array(v)
        def score(t):
            w=1/(v+t);m=np.dot(w,y)/w.sum()
            return np.sum(w*w*(y-m)**2)-w.sum()+np.sum(w*w)/w.sum()
        expected=0 if score(0)<=0 else brentq(score,0,100)
        tau=reml(y,v)
        assert abs(tau-expected)<1e-6
        sm=combine_effects(y,v,method_re='chi2')
        out=intervals(y,v,max(0,sm.tau2))
        if sm.tau2>=0:
            _,ci_re,_,_=sm.conf_int(use_t=False)
            _,_,_,ci_hkt=sm.conf_int(use_t=True)
            assert np.allclose(out['wald'],ci_re)
            assert np.allclose(out['hk'],ci_hkt)
            checked+=1
        assert np.diff(out['modified_hk'])[0]+1e-12>=np.diff(out['hk'])[0]
        assert (out['prediction_t_k_minus_2'] is None)==(len(y)==2)
    print(f'4 REML profile/score fixtures; {checked} nonnegative DL fixtures match statsmodels Wald/HK; interval invariants passed.')
