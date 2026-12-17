from run import *
from concurrent.futures import ThreadPoolExecutor
P='(MitraClip[tiab] OR "edge-to-edge"[tiab] OR TEER[tiab] OR PASCAL[tiab] OR "percutaneous repair"[tiab] OR "transcatheter mitral valve repair"[tiab])'
M='("secondary mitral regurgitation"[tiab] OR "functional mitral regurgitation"[tiab] OR "mitral regurgitation"[tiab] AND "heart failure"[tiab])'
C='("medical therapy alone"[tiab] OR "medical therapy only"[tiab:~0] OR "medical treatment alone"[tiab] OR "GDMT alone"[tiab] OR "GDMT only"[tiab:~0] OR "guideline-directed medical therapy alone"[tiab:~0] OR "optimal medical therapy alone"[tiab])'
R='("randomized controlled trial"[pt] OR random*[tiab])'
q='('+M+' AND '+P+' AND '+C+' AND '+R+') OR (COAPT[ti] OR "MITRA-FR"[ti] OR "RESHAPE-HF2"[ti] OR "RESHAPE HF2"[ti] OR EDGEFIRM[ti]) OR (30280640[uid] OR 30145927[uid] OR 31476260[uid] OR 39216092[uid] OR 36876756[uid] OR 36357085[uid] OR 42503500[uid])'
def job(args):
 name,fn=args
 try:
  res=fn(); print(name,res.get('count') if isinstance(res,dict) else len(res),flush=True);return name,res
 except Exception as e: print(name,str(e),flush=True);return name,{'error':str(e)}
def api(p):
 r,m=get('https://api.openalex.org/works/https://pubmed.ncbi.nlm.nih.gov/'+p,{}); a=json.loads(r)
 return dict(m,count=len(a['referenced_works']),seed_openalex=a['id'],doi=a.get('doi'),ref_work_urls=a['referenced_works'])
def drks():
 r,m=get('https://drks.de/search/en/trial/DRKS00039479',{})
 return dict(m,identifier_present='DRKS00039479' in r.decode(errors='ignore'),page_bytes=len(r))
def official():
 r,m=get(CT+'/NCT07414225',{}); v=json.loads(r); s=v['protocolSection']
 return dict(m,nct_id=s['identificationModule']['nctId'],acronym=s['identificationModule']['acronym'],overall_status=s['statusModule']['overallStatus'],has_results=v['hasResults'],last_update=s['statusModule']['lastUpdatePostDateStruct']['date'],arms=[{'arm':a['label'],'kind':a['type']} for a in s['armsInterventionsModule']['armGroups']])
jobs=[('focused_first_read',lambda:pm(q)),('drug_free_registry_control',lambda:ct('NCT07414225 OR EDGEFIRM OR DRKS00039479')),('star_registry',official),('drks_direct',drks)]+[('openalex_cites_'+i,lambda i=i:api(i)) for i in CITATION_SEEDS+['42503500']]
with ThreadPoolExecutor(4) as ex: d=dict(ex.map(job,jobs))
(D/'extra-checks.json').write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
