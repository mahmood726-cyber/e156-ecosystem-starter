from pathlib import Path
import argparse,datetime,hashlib,json,re,time,urllib.parse,urllib.request
import sys
here=Path(__file__).resolve().parent.parent
for loc in (here/'psx-shadow-gap-checks-2000',here/'pilot20'):
 if loc.is_dir(): sys.path.insert(0,str(loc))
from retrieval_checks import C,search
LANES=('mteer','af','tb','vivax','finerenone')
PM={
'mteer':'("Mitral Valve Insufficiency"[Mesh] OR "mitral regurgitation"[tiab]) AND ("edge-to-edge"[tiab] OR TEER[tiab] OR MitraClip[tiab] OR PASCAL[tiab] OR "transcatheter mitral valve repair"[tiab] OR "percutaneous repair"[tiab] OR "percutaneous mitral valve repair"[tiab] OR "percutaneous mitral-valve repair"[tiab] OR "MITRA-FR"[tiab])',
'af':'("Atrial Fibrillation"[Mesh] OR "atrial fibrillation"[tiab]) AND ("Catheter Ablation"[Mesh] OR ablat*[tiab] OR "pulmonary vein isolation"[tiab] OR PVI[tiab] OR postablation[tiab] OR "post-ablation"[tiab]) AND ("Anticoagulants"[Mesh] OR anticoagula*[tiab] OR antithrombotic*[tiab] OR aspirin[tiab] OR antiplatelet*[tiab] OR "Platelet Aggregation Inhibitors"[Mesh] OR apixaban[tiab] OR rivaroxaban[tiab] OR edoxaban[tiab] OR dabigatran[tiab] OR warfarin[tiab] OR DOAC[tiab] OR DOACs[tiab])',
'tb':'("Tuberculosis, Multidrug-Resistant"[Mesh] OR "rifampicin-resistant tuberculosis"[tiab] OR "rifampin-resistant tuberculosis"[tiab] OR "multidrug-resistant tuberculosis"[tiab] OR "drug-resistant tuberculosis"[tiab] OR RR-TB[tiab] OR MDR-TB[tiab]) AND (bedaquiline[tiab] OR pretomanid[tiab] OR delamanid[tiab] OR BPaL*[tiab] OR BDLLfxC[tiab] OR shorter[tiab] OR "short course"[tiab] OR "short-course"[tiab] OR "all-oral"[tiab] OR "TB-PRACTECAL"[tiab] OR endTB[tiab] OR ZeNix[tiab])',
'vivax':'("Malaria, Vivax"[Mesh] OR vivax[tiab]) AND (tafenoquine[tiab] OR primaquine[tiab] OR Krintafel[tiab] OR Kozenis[tiab] OR DETECTIVE[tiab] OR GATHER[tiab] OR INSPECTOR[tiab] OR EFFORT[tiab])',
'finerenone':'(finerenone[tiab] OR Kerendia[tiab] OR "BAY 94-8862"[tiab] OR "FIDELIO-DKD"[tiab] OR "FIGARO-DKD"[tiab] OR "FINEARTS-HF"[tiab] OR "FIND-CKD"[tiab])',
}
CT={
'mteer':'(mitral regurgitation OR mitral insufficiency) AND (MitraClip OR PASCAL OR edge-to-edge OR TEER OR MITRA-FR)',
'af':'atrial fibrillation AND (catheter ablation OR pulmonary vein isolation) AND (anticoagulation OR antithrombotic OR aspirin OR rivaroxaban OR apixaban OR warfarin OR dabigatran OR edoxaban)',
'tb':'(rifampicin-resistant tuberculosis OR rifampin-resistant tuberculosis OR multidrug-resistant tuberculosis OR drug-resistant tuberculosis) AND (bedaquiline OR pretomanid OR delamanid OR shorter OR short-course OR endTB OR ZeNix)',
'vivax':'(Plasmodium vivax OR vivax malaria) AND (primaquine OR tafenoquine OR Krintafel OR Kozenis OR INSPECTOR OR EFFORT)',
'finerenone':'finerenone OR Kerendia OR BAY 94-8862 OR FIDELIO-DKD OR FIGARO-DKD OR FINEARTS-HF OR FIND-CKD',
}
EXTRA={'tb':({'36368336','39366400','36053506','40683298'},{'NCT03086486','NCT03896685'}),'vivax':({'37236221'},{'NCT02802501'})}
def reg(q):
 url='https://clinicaltrials.gov/api/v2/studies?'+urllib.parse.urlencode({'query.term':q,'countTotal':'true','pageSize':1000,'fields':'NCTId'})
 with urllib.request.urlopen(url,timeout=17) as resp: raw=resp.read()
 d=json.loads(raw);a=[x['protocolSection']['identificationModule']['nctId'] for x in d['studies']]
 if d.get('nextPageToken') or d['totalCount']!=len(set(a)):raise ValueError('incomplete registry snapshot')
 return {'url':url,'query':q,'status_filter':None,'count':d['totalCount'],'ids':a,'sha256':hashlib.sha256(raw).hexdigest(),'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
def main():
 p=argparse.ArgumentParser();p.add_argument('snapshot',type=Path);p.add_argument('--output',type=Path,default=Path('search-first-2026-12-17.json'));a=p.parse_args()
 raw=a.snapshot.read_bytes();base=json.loads(raw)
 answer={'status':'Additive search QA only. No eligibility or exclusion decisions. All pre-existing routes kept.','legacy_snapshot_sha256':hashlib.sha256(raw).hexdigest(),'lanes':{}}
 for name in LANES:
  r=base['lanes'][name]
  legacy_pm={v for k,l in r['sets'].items() if k.startswith('pubmed') for v in l}
  legacy_ct={v for k,l in r['sets'].items() if k.startswith('registry') for v in l}
  add_pm,add_ct=EXTRA.get(name,(set(),set()))
  control_pm={p for g in r['groups'] for p in g['pmids']}|add_pm
  control_ct={g['registry'] for g in r['groups'] if g['registry']}|add_ct
  obj={'previous_pubmed':len(legacy_pm),'previous_registry':len(legacy_ct),'previous_priority':r['n']['pubmed_priority'],'known_pmids':sorted(control_pm),'known_registry':sorted(control_ct),'checked_routes':{},'no_auto_exclusions':True,'independent_human_decisions':0}
  for tag,op in [('pubmed',lambda:search(PM[name])),('clinicaltrials_gov',lambda:reg(CT[name]))]:
   try:obj['checked_routes'][tag]=op()
   except Exception as e:obj['checked_routes'][tag]={'error':str(e),'query':PM[name] if tag=='pubmed' else CT[name]}
  for key,old,control in [('pubmed',legacy_pm,control_pm),('clinicaltrials_gov',legacy_ct,control_ct)]:
   rr=obj['checked_routes'][key]
   if 'error' not in rr:
    found=set(rr['ids'])
    if key=='clinicaltrials_gov':assert all(re.fullmatch(r'NCT[0-9]{8}',x) for x in found)
    obj[key+'_reconciliation']={'added_by_live_query':sorted(found-old),'previous_not_in_live_preserved':sorted(old-found),'exact_id_union_count':len(old|found),'known_controls_not_retrieved_live':sorted(control-found),'known_controls_absent_from_both':sorted(control-found-old)}
  answer['lanes'][name]=obj;a.output.write_text(json.dumps(answer,indent=2,ensure_ascii=False)+'\n')
  print(name,[(k,x.get('count',x.get('error')),len(obj.get(k+'_reconciliation',{}).get('added_by_live_query',[]))) for k,x in obj['checked_routes'].items()],flush=True)
if __name__=='__main__':main()
