"""ADHERE partial replay: no Cox/MAIC refit, no AllMeta claim. Python 3 + scipy + statsmodels."""
import csv, json, math
from pathlib import Path
from scipy.stats import beta, norm, fisher_exact
from statsmodels.stats.proportion import confint_proportions_2indep
base=Path(__file__).resolve().parent
stem='PSX36-Regulatory-10.1016-S1474-4422-24-00309-0'
rows={r['id']:r for r in csv.DictReader((base/(stem+'-extraction-v0.1.csv')).open())}
def cp(x,n):
    return [0 if x==0 else beta.ppf(.025,x,n-x+1),1 if x==n else beta.ppf(.975,x+1,n-x)]
def wald(x,n):
    p=x/n; e=norm.ppf(.975)*math.sqrt(p*(1-p)/n); return [p-e,p+e]
def pct(x): return [round(100*y,1) for y in x]
res={'exact_stage_A':{},'stage_B_descriptive':{},'model_replay':'not performed: IPD/SAP unavailable'}
for key in ['A01','A02','A03','A04','A05']:
    r=rows[key]; x,n=int(r['events']),int(r['n']); ci=pct(cp(x,n)); expected=[float(r['lower']),float(r['upper'])]; assert ci==expected,(key,ci,expected)
    res['exact_stage_A'][key]={'estimate_pct':100*x/n,'cp95_pct':ci,'match_published':True}
for key in ['B02','B03']:
    r=rows[key]; x,n=int(r['events']),int(r['n']); ci=pct(wald(x,n)); expected=[float(r['lower']),float(r['upper'])]; assert ci==expected,(key,ci,expected)
    res['stage_B_descriptive'][key]={'estimate_pct':100*x/n,'wald95_pct':ci,'cp95_pct':pct(cp(x,n)),'wald_match_published':True}
a,b=rows['B02'],rows['B03']; x,n,y,m=map(int,[a['events'],a['n'],b['events'],b['n']]); rd=x/n-y/m; rr=(x/n)/(y/m); se=math.sqrt(1/x-1/n+1/y-1/m)
res['stage_B_descriptive'].update({'risk_difference_pp':100*rd,'RD95_Newcombe_pp':[100*v for v in confint_proportions_2indep(x,n,y,m,method='newcomb',compare='diff')],'RR':rr,'RR95_log_Wald':[math.exp(math.log(rr)-1.959964*se),math.exp(math.log(rr)+1.959964*se)],'fisher_p':fisher_exact([[x,n-x],[y,m-y]]).pvalue,'warning':'Observed event fractions over variable follow-up; not a fixed-time risk or adjusted HR.'})
h=rows['B01']; hr,lo,hi=map(float,[h['published'],h['lower'],h['upper']]); se=(math.log(hi)-math.log(lo))/(2*norm.ppf(.975)); res['HR_rounded_consistency']={'HR':hr,'log_SE':se,'approx_p':2*norm.sf(abs(math.log(hr)/se)),'registry_p':.000039,'not_Cox_refit':True}
assert 214-6+13==221 and 49+97+68==214 and 63+165+94==322 and 111+110==221 and 629-287==342 and 306-20+36==322
res['flow_checks']='pass; 13 without per-protocol ECI entered, 6 with ECI withdrew; original paper already explains.'
print(json.dumps(res,indent=2)); (base/(stem+'-results-v0.1.json')).write_text(json.dumps(res,indent=2)+'\n')