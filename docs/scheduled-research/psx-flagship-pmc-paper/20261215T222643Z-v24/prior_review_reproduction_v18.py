"""Post hoc diagnostic reproduction of another review's binary results; never a primary PSX analysis.
Only observed subject counts accepted in valid subject-risk calculation. Unsafe historical reproduction
requires explicit override and remains flagged. No AllMeta execution, no human verification.
"""
from pathlib import Path
import csv, math, json
from statistics import NormalDist
from scipy.stats import t
P=Path(__file__).parent

def rows():
    with (P/'prior_review_inputs_v18.csv').open() as f: return list(csv.DictReader(f))

def dl(rows, *, use_published=False, reproduce_invalid=False):
    if len(rows)<2 or len({r['trial'] for r in rows})!=len(rows) or len({r['outcome'] for r in rows})!=1:
        raise ValueError('incompatible or repeated trial/outcome')
    effects=[]; invalid=[]
    for r in rows:
        if use_published and r['published_event_unit']!='people':
            invalid.append(r['trial'])
            if not reproduce_invalid: raise ValueError('recurrent counts cannot enter subject-risk calculation')
        a,b=map(int,(r['published_intervention_events'],r['published_control_events']) if use_published else (r['source_intervention_people'],r['source_control_people']))
        n,m=map(int,(r['intervention_n'],r['control_n']))
        if not (0<a<n and 0<b<m): raise ValueError('invalid count for log RR formula')
        y=math.log((a/n)/(b/m));v=1/a-1/n+1/b-1/m
        effects.append(dict(trial=r['trial'],a=a,b=b,n=n,m=m,log_rr=y,variance=v,rr=math.exp(y),se=math.sqrt(v)))
    k=len(effects); w=[1/e['variance'] for e in effects]; sw=sum(w); y=[e['log_rr'] for e in effects]; m=sum(a*b for a,b in zip(w,y))/sw
    Q=sum(a*(b-m)**2 for a,b in zip(w,y)); tau=max(0,(Q-(k-1))/(sw-sum(a*a for a in w)/sw));w=[1/(e['variance']+tau) for e in effects];sw=sum(w);m=sum(a*b for a,b in zip(w,y))/sw
    for e,weight in zip(effects,w):e['weight']=weight/sw
    q=sum(a*(b-m)**2 for a,b in zip(w,y))/(k-1)
    def interval(critical,se):return [math.exp(m),math.exp(m-critical*se),math.exp(m+critical*se)]
    return dict(invalid_subject_risk_rows=invalid,status='INVALID MODEL REPRODUCTION ONLY' if invalid else 'PROVISIONAL CRUDE OBSERVED FRACTIONS; not censoring-adjusted or primary PSX',study_effects=effects,Q=Q,I2_percent=max(0,1-(k-1)/Q)*100 if Q else 0,tau2_DL=tau,DL_Wald=interval(NormalDist().inv_cdf(.975),math.sqrt(1/sw)),DL_modified_HK_illustrative=interval(t.ppf(.975,k-1),math.sqrt(max(1,q)/sw)))

def run():
    r=rows(); h=[x for x in r if x['outcome']=='HF hospitalization']; m=[x for x in r if x['outcome']=='all-cause mortality']
    return {'status':'Post hoc diagnostic; no primary model changes; no human signoff','published_HFH_invalid_reproduction':dl(h,use_published=True,reproduce_invalid=True),'candidate_subject_count_HFH_illustration':dl(h),'published_mortality_RR_reproduction':dl(m,use_published=True)}
if __name__=='__main__':
    out=run();(P/'prior_review_reproduction_v18.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
