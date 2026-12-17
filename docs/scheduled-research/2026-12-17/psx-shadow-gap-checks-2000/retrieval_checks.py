import argparse,json,urllib.request,urllib.parse,hashlib,time,datetime
from pathlib import Path
WEB='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi'
END='2026/12/17'
RCT='(randomized controlled trial[pt] OR randomised[tiab] OR randomized[tiab] OR randomly[tiab])'
C={
'mteer':('("Mitral Valve Insufficiency"[mh] OR "mitral regurgitation"[tiab]) AND (MitraClip[tiab] OR PASCAL[tiab] OR "edge-to-edge"[tiab] OR TEER[tiab] OR "transcatheter mitral valve repair"[tiab])',
'2024/09/02','2023/09/02','https://www.monaldi-archives.org/macd/article/view/3264',
'Exact 2 Sep 2024 date in candidate prior review of the three known trials; not proof of latest coverage.'),
'af':('("Atrial Fibrillation"[mh] OR "atrial fibrillation"[tiab]) AND (ablat*[tiab] OR "pulmonary vein isolation"[tiab]) AND ("Anticoagulants"[mh] OR anticoagula*[tiab] OR antithrombotic*[tiab] OR dabigatran[tiab] OR rivaroxaban[tiab] OR apixaban[tiab] OR edoxaban[tiab] OR warfarin[tiab] OR DOAC[tiab] OR DOACs[tiab])',
'2025/11/13','2024/11/13','https://academic.oup.com/ehjopen/article/6/3/oeag067/8688711',
'Exact prior candidate review date; diagnostic prioritization only, does not replicate the earlier priority wording.'),
'tb':('("Tuberculosis, Multidrug-Resistant"[mh] OR "rifampicin resistant tuberculosis"[tiab] OR "rifampicin-resistant tuberculosis"[tiab] OR "multidrug resistant tuberculosis"[tiab] OR "multidrug-resistant tuberculosis"[tiab] OR "drug-resistant tuberculosis"[tiab] OR "RR-TB"[tiab] OR "MDR-TB"[tiab]) AND (short*[tiab] OR "all-oral"[tiab] OR alloral[tiab] OR bedaquiline[tiab] OR BPaLM[tiab] OR "TB-PRACTECAL"[tiab] OR endTB[tiab])',
'2023/07/01','2022/07/01','https://pubmed.ncbi.nlm.nih.gov/39354416/',
'Reported scope through July 2023, not exact day. First of month used conservatively for diagnostic window; prior review includes wider regimens.'),
'vivax':('("Malaria, Vivax"[mh] OR "Plasmodium vivax"[tiab] OR "P vivax"[tiab]) AND (primaquine[tiab] OR tafenoquine[tiab])',
'2023/06/08','2022/06/08','https://pubmed.ncbi.nlm.nih.gov/37748496/',
'Exact update date from a primaquine-focused, broader IPD search; not coverage of all tafenoquine trials.'),
'finerenone':('(finerenone[tiab] OR Kerendia[tiab] OR FIDELIO-DKD[tiab] OR FIGARO-DKD[tiab] OR FINEARTS-HF[tiab])',
'2024/09/01','2023/09/01','https://onlinelibrary.wiley.com/doi/full/10.1002/clc.70065',
'Exact reported date from a broader cardiovascular finerenone review. Drug-only route protects CKD/HF scope boundaries for humans.'),
}
def search(q):
 qs=urllib.parse.urlencode({'db':'pubmed','retmode':'json','retmax':9999,'term':q})
 err=None
 for retry in range(3):
  try:
   with urllib.request.urlopen(WEB+'?'+qs,timeout=14) as x:raw=x.read()
   break
  except (OSError,TimeoutError) as e:
   err=e;time.sleep(1.2*(retry+1))
 else: raise RuntimeError(str(err))
 data=json.loads(raw);e=data['esearchresult'];ids=e['idlist'];n=int(e['count'])
 assert len(ids)==len(set(ids))==n,(n,len(ids))
 time.sleep(.38)
 return {'term':q,'requested_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ids':ids,'count':n,'translation':e['querytranslation'],'warnings':e.get('warninglist',{}),'errors':e.get('errorlist',{}),'response_sha256':hashlib.sha256(raw).hexdigest()}
def dp(lo,f):return f'{lo}:{END}[{f}]'
def main():
 p=argparse.ArgumentParser();p.add_argument('route_snapshot',type=Path);p.add_argument('--output',type=Path,default=Path('gap-check-2026-12-17.json'));args=p.parse_args();path=args.route_snapshot
 src=json.loads(path.read_bytes());o={'kind':'Shadow PubMed gap and known-report checks; not screening or complete search','source_routes_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'lanes':{}}
 target=args.output
 for name,(base,lo,overlap,ref,caveat) in C.items():
  anchors=sorted({p for g in src['lanes'][name]['groups'] for p in g['pmids']})
  anchor_q=' OR '.join(p+'[uid]' for p in anchors)
  broad=f'({base}) AND ({dp(overlap,"dp")} OR {dp(overlap,"crdt")})'
  recent=f'({base}) AND ({dp(lo,"dp")} OR {dp(lo,"crdt")})'
  checks={'broad_overlap':broad,'tight_recent':f'({recent}) AND {RCT}','all_years_known_control':f'({base}) AND ({anchor_q})'}
  a={'candidate_prior_source':ref,'cutoff_caveat':caveat,'as_of':END,'anchors':anchors,'routes':{},'human_decisions':0,'exclusions':0,'existing_routes_retained':True}
  for key,q in checks.items():
   try:a['routes'][key]=search(q)
   except Exception as e:a['routes'][key]={'term':q,'error':str(e)}
  route=lambda k:set(a['routes'][k].get('ids',[]))
  wide,tight,known=[route(k) for k in checks]
  if not any('error' in v for v in a['routes'].values()):
   if not tight<=wide:a['route_note']='The current tight set is not nested. Do not infer a protected difference without further review.'
   a['coverage']={'broad_count':len(wide),'tight_count':len(tight),'overlap_only_protected_ids':sorted(wide-tight),'known_report_in_tight':sorted(set(anchors)&tight),'known_report_in_broad':sorted(set(anchors)&wide),'known_report_not_retrieved_by_untimed_concept_query':sorted(set(anchors)-known)}
  o['lanes'][name]=a
  target.write_text(json.dumps(o,indent=2)+'\n')
  print(name,[x.get('count',x.get('error')) for x in a['routes'].values()],a.get('coverage',{}).get('known_report_not_retrieved_by_untimed_concept_query'),flush=True)
if __name__=='__main__':main()
