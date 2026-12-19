#!/usr/bin/env python3
"""Independent source-design diagnostic; not AllMeta or a native benchmark rerun."""
from math import sqrt, isclose
from statsmodels.stats.meta_analysis import effectsize_smd
import json
def contrast(a,s,b,t,n,paired_t):
    md=a-b
    paired_se=abs(md/paired_t)
    independent_se=sqrt((s*s+t*t)/n)
    rho=(s*s+t*t-n*paired_se**2)/(2*s*t)
    g,var=effectsize_smd(a,s,n,b,t,n)
    assert -1 <= rho <= 1
    assert isclose(paired_se,sqrt((s*s+t*t-2*rho*s*t)/n),rel_tol=1e-12)
    return dict(md=md,paired_se=paired_se,independent_se=independent_se,implied_rho=rho,se_ratio=independent_se/paired_se,independent_g=float(g),independent_var=float(var))
out={"left":contrast(.13,.82,-.25,.71,12,5.4),"right":contrast(.11,.81,-.25,.71,12,3.57)}
for name,a,b in [("reduction",1.05,.15),("signed_change",-1.05,-.15)]:
    g,v=effectsize_smd(a,2,70,b,1.7,70)
    out[name]={"g":float(g),"variance":float(v)}
assert isclose(out["signed_change"]["g"],-out["reduction"]["g"],rel_tol=1e-12)
assert isclose(out["signed_change"]["variance"],out["reduction"]["variance"],rel_tol=1e-12)
print(json.dumps(out,indent=2))
