import csv,json,math,pathlib,datetime
import numpy as np
from scipy.optimize import minimize_scalar,brentq
from scipy.stats import t,norm
P=pathlib.Path(__file__).parent
Z=1.959963984540054

def load():
    with (P/'candidate_v05.csv').open() as f:
        r=list(csv.DictReader(f))
    assert len({x['nct'] for x in r})==len(r)
    for x in r:
        if (x['metric'],x['endpoint'],x['time_months'],x['direction'])!=('HR','all-cause mortality','24','TEER vs medical therapy'):raise ValueError('incompatible estimand')
        a,b,c=map(float,(x['ci_lower'],x['hr'],x['ci_upper']));assert 0<a<b<c
    return r

def calc(y,v):
    k=len(y);assert k>=2
    def moments(tau):
        w=1/(v+tau); mu=np.sum(w*y)/sum(w); return w,mu,np.sum(w*(y-mu)**2)
    def objective(tau):
        w,_,q=moments(tau);return .5*(sum(np.log(v+tau))+np.log(sum(w))+q)
    cap=max(1.,float(np.var(y))*100);opt=minimize_scalar(objective,bounds=(0,cap),method='bounded',options={'xatol':1e-13});assert opt.success and opt.x<cap*.999
    tau=float(opt.x if opt.fun<objective(0) else 0);w,m,q=moments(tau);w0,m0,Q=moments(0)
    # Independent score root; derivative of restricted likelihood, algebraically distinct from optimization.
    def score(x):
        w,m,_=moments(x);return float(np.sum(w*w*(y-m)**2)-np.sum(w)+np.sum(w*w)/np.sum(w))
    tau2=brentq(score,0,cap) if score(0)>0 and score(cap)<0 else 0.
    assert abs(tau-tau2)<1e-6,(tau,tau2)
    def ci(mu,sd,crit):return [float(math.exp(mu)),float(math.exp(mu-crit*sd)),float(math.exp(mu+crit*sd))]
    return {'k':k,'tau2':tau,'tau2_score_check':tau2,'Q':float(Q),'I2_pct':float(max(0,1-(k-1)/Q)*100 if Q else 0),'q_hk':float(q/(k-1)),'REML_modified_HK':ci(m,math.sqrt(max(1,q/(k-1))/sum(w)),t.ppf(.975,k-1)),'REML_Wald':ci(m,math.sqrt(1/sum(w)),Z),'common_effect':ci(m0,math.sqrt(1/sum(w0)),Z)}

if __name__=='__main__':
    rows=load();y=np.log([float(r['hr']) for r in rows]);se=np.array([math.log(float(r['ci_upper'])/float(r['ci_lower']))/(2*Z) for r in rows]);v=se**2
    res=calc(y,v);res['status']='PROVISIONAL; no human signoff; known-item retrieval; not AllMeta execution';res['n_analysis_cohort']=sum(int(r['analysis_intervention'])+int(r['analysis_control']) for r in rows);res['leave_one_out']={r['study']:calc(np.delete(y,i),np.delete(v,i)) for i,r in enumerate(rows)}
    (P/'analysis_preview.json').write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
    bus={'_schema':'ma-studies-v1','_savedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'studies':[{'label':r['study']+' [PROVISIONAL]','est':float(a),'se':float(b),'moderator':None,'group':None,'year':year} for r,a,b,year in zip(rows,y,se,[2018,2019,2024])]}
    (P/'allmeta_PROVISIONAL_import.json').write_text(json.dumps(bus,indent=2));(P/'allmeta_import_NOTICE.txt').write_text('Schema-compatible offline export only; not an AllMeta run. HR log scale; 24-month all-cause mortality; candidate values not human verified. Do not merge with unrelated outcomes or existing bus rows. Import into an isolated session only after checking estimand and verification. Bus schema does not intrinsically enforce outcome compatibility.\n')
