import datetime as dt,hashlib,json,re,time,urllib.parse as p,urllib.request as u
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
A='("atrial fibrillation"[tiab] OR "atrial fibrillation"[Mesh])'
B='(ablat*[tiab] OR "pulmonary vein isolation"[tiab] OR PVI[tiab])'
C='(anticoagula*[tiab] OR antithrombotic*[tiab] OR DOAC*[tiab] OR rivaroxaban[tiab] OR dabigatran[tiab] OR aspirin[tiab])'
D='(discontinu*[tiab] OR withdraw*[tiab] OR cessat*[tiab] OR stop*[tiab] OR suspend*[tiab] OR interrupt*[tiab] OR "no anticoagulation"[tiab] OR aspir*[tiab])'
E='("Randomized Controlled Trial"[pt] OR "Controlled Clinical Trial"[pt] OR random*[tiab] OR trial[tiab])'
F='("after ablation"[tiab:~0] OR "after catheter ablation"[tiab:~0] OR "following ablation"[tiab:~0] OR "post-ablation"[tiab] OR "post catheter ablation"[tiab:~0] OR "after pulmonary vein isolation"[tiab:~0])'
pr={'all_years_withdrawal_priority':f'{A} AND {B} AND {C} AND {D} AND {E}','explicit_post_ablation_priority':f'{A} AND {F} AND {C} AND {D} AND {E}','six_month_overlap_priority':f'{A} AND {B} AND {C} AND {D} AND {E} AND 2025/05/13:2026/12/17[dp]'}
cr={'randomized_ablation_and_oac':'atrial fibrillation AND (catheter ablation OR pulmonary vein isolation) AND (anticoagulation OR aspirin OR rivaroxaban OR dabigatran OR warfarin OR apixaban OR edoxaban) AND AREA[DesignAllocation]RANDOMIZED','withdrawal_registry_priority':'atrial fibrillation AND (catheter ablation OR pulmonary vein isolation) AND (anticoagulation OR aspirin OR rivaroxaban OR dabigatran OR warfarin OR apixaban OR edoxaban) AND (withdrawal OR discontinuation OR cessation OR stop OR intermittent) AND AREA[DesignAllocation]RANDOMIZED'}
PM=['37921923','39247263','40886309','41211931']
CT=['NCT01959425','NCT02067182','NCT02168829','NCT04432220','NCT06216769']
def query(job):
 i,k,q=job
 if i=='pubmed':
  url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?'+p.urlencode(dict(db='pubmed',term=q,retmax=9999,retmode='json'))
 else: url='https://clinicaltrials.gov/api/v2/studies?'+p.urlencode({'query.term':q,'pageSize':1000,'fields':'NCTId','countTotal':'true'})
 t=dt.datetime.now(dt.timezone.utc).isoformat()
 try:
  with u.urlopen(url,timeout=14) as r:b=r.read()
  x=json.loads(b);base=dict(database=i,query=q,url=url,requested_utc=t,response_sha256=hashlib.sha256(b).hexdigest())
  if i=='pubmed':
   x=x['esearchresult'];ids=x['idlist'];n=int(x['count']);base.update(translation=x['querytranslation'],warnings=x.get('warninglist',{}),errors=x.get('errorlist',{}))
  else:
   assert not x.get('nextPageToken');ids=[a['protocolSection']['identificationModule']['nctId'] for a in x['studies']];n=x['totalCount']
  assert len(ids)==len(set(ids))==n
  return k,dict(base,ids=ids,count=n,controls={v:v in ids for v in (PM if i=='pubmed' else CT)})
 except Exception as e:return k,dict(database=i,query=q,url=url,requested_utc=t,error=str(e))
jobs=[('pubmed',k,v) for k,v in pr.items()]+[('registry',k,v) for k,v in cr.items()]
with ThreadPoolExecutor(3) as ex:a=dict(ex.map(query,jobs))
Path('af-shadow.json').write_text(json.dumps(a,separators=(',',':'))+'\n')
for k,v in a.items():print(k,v.get('count',v.get('error')),v.get('controls'),v.get('warnings'))
