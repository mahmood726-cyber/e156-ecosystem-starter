"""Independent common-effect inverse variance log-OR reproduction of Yun et al Figure 2.
Inputs transcribed from rendered arXiv v2 p14; not newly verified trial records.
No JAMA source documents accessed by this program. No AllMeta or fresh LLM run.
"""
import csv, math, json, pathlib
from collections import defaultdict
p=pathlib.Path(__file__).parent
rows=list(csv.DictReader((p/'PSX36-AI-10.48550-arxiv.2405.01686-fig2-v1.csv').open()))
groups=defaultdict(list)
for r in rows: groups[r['panel']].append(r)
expected={'reference':(.92,.79,1.07),'GPT4':(.92,.80,1.07),'Mistral':(.92,.80,1.07)}
def calc(rows):
    out=[]
    for r in rows:
        a,n,c,m=[int(r[k]) for k in ('events_t','n_t','events_c','n_c')]
        b,d=n-a,m-c
        assert min(a,b,c,d)>0
        y=math.log(a*d/(b*c)); v=sum(1/x for x in (a,b,c,d)); se=math.sqrt(v)
        out.append(dict(study=r['study'],log_or=y,variance=v,or_ci=[math.exp(y),math.exp(y-1.96*se),math.exp(y+1.96*se)],w=1/v))
    sw=sum(x['w'] for x in out); mu=sum(x['w']*x['log_or'] for x in out)/sw; se=1/math.sqrt(sw)
    q=sum(x['w']*(x['log_or']-mu)**2 for x in out)
    for x in out:x['weight_pct']=100*x['w']/sw
    return dict(rows=out,log_or=mu,se=se,pooled=[math.exp(mu),math.exp(mu-1.96*se),math.exp(mu+1.96*se)],Q=q,I2=max(0,(q-len(out)+1)/q)*100 if q else 0)
res={}
for name,rr in groups.items():
    ans=calc(rr);ans['pooled_round_match']=[abs(a-b)<=.005000001 for a,b in zip(ans['pooled'],expected[name])]
    ans['study_round_matches']=sum(abs(a-float(r[k]))<=.005000001 for x,r in zip(ans['rows'],rr) for a,k in zip(x['or_ci'],('published_or','published_low','published_high')))
    ans['weight_round_matches']=sum(abs(x['weight_pct']-float(r['published_weight_pct']))<=.050000001 for x,r in zip(ans['rows'],rr))
    res[name]=ans
# Independent cross-check via statsmodels fixed effect routine, no fresh AI output.
from statsmodels.stats.meta_analysis import combine_effects
import numpy as np
for k,v in res.items():
    x=combine_effects(np.array([r['log_or'] for r in v['rows']]),np.array([r['variance'] for r in v['rows']]))
    assert abs(x.mean_effect_fe-v['log_or'])<1e-12 and abs(x.sd_eff_w_fe-v['se'])<1e-12
    v['statsmodels_FE_crosscheck']=True
print(json.dumps(res,indent=2))
