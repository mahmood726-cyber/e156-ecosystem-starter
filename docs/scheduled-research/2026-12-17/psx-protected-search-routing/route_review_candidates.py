"""Combine published PSX routes for navigation, never for exclusion or adjudication."""
import argparse,collections,hashlib,json,re
from pathlib import Path
RULES={
 'pubmed_priority':('pmid','priority','title_abstract_if_unresolved'),
 'pubmed_refined_nonpriority':('pmid','protected','title_abstract_if_unresolved'),
 'pubmed_prior_only':('pmid','protected','title_abstract_if_unresolved'),
 'pubmed_citation_linked_seeds_outside_queries':('pmid','seed','find_full_report'),
 'registry_refined':('nct','registry','registry_if_definitive'),
 'registry_prior_only':('nct','registry','registry_if_definitive'),
 'registry_linked_seeds_outside_queries':('nct','seed','registry_if_definitive'),
}
ID={'pmid':r'[1-9][0-9]*','nct':r'NCT[0-9]{8}'}
LANES=('mteer','af','tb','vivax','finerenone')
def prepare(b):
 if set(b['lanes'])!=set(LANES):raise ValueError('expect five named reviews')
 out={}; summary={}
 for review in LANES:
  source=b['lanes'][review]
  if set(source['sets'])!=set(RULES):raise ValueError(f'{review}: unknown or missing routes')
  keys={}
  for route in RULES:
   scheme,speed,initial=RULES[route]
   for raw in source['sets'][route]:
    if not isinstance(raw,str) or not re.fullmatch(ID[scheme],raw):raise ValueError(f'{review}: invalid {scheme}')
    rec=keys.setdefault((scheme,raw),{'review':review,'scheme':scheme,'id':raw,'retrieval_routes':[],'candidate_families':[],'proposed_route':initial,'human_a':None,'human_b':None,'adjudication':None})
    rec['retrieval_routes'].append(route)
    if speed=='seed':rec['proposed_route']=initial
  for family in source['groups']:
   if any(family.get(k) is not None for k in ['decision_a','decision_b','adjudication']):raise ValueError('refuse to import reviewer decisions')
   for scheme,ids in [('pmid',family['pmids']),('nct',[family['registry']])]:
    for i in ids:
     if (scheme,i) in keys:
      rec=keys[(scheme,i)]
      rec['candidate_families'].append(family['name'])
      if scheme=='pmid':rec['proposed_route']='find_full_report'
  for multi in b['linked_multi_trial_reports']:
   if multi['lane']==review and ('pmid',multi['pmid']) in keys:
    rec=keys['pmid',multi['pmid']]
    rec['proposed_route']='find_full_report'
    rec['candidate_families']=sorted(set(rec['candidate_families'])|set(multi['parents']))
    rec['multi_trial_report']=True
  for value in keys.values():
   value['candidate_families']=sorted(set(value['candidate_families']))
   value['independent_human_disposition']='pending'
  out[review]=list(keys.values())
  route_kind=collections.Counter(x['proposed_route'] for x in keys.values())
  priority=len(source['sets']['pubmed_priority'])
  protected=set(source['sets']['pubmed_refined_nonpriority'])|set(source['sets']['pubmed_prior_only'])
  protected-=set(source['sets']['pubmed_priority'])
  summary[review]={'unique_pmids':sum(k[0]=='pmid' for k in keys),'unique_ncts':sum(k[0]=='nct' for k in keys),'published_priority_pmids':priority,'protected_nonpriority_pmids':len(protected),'proposed_navigation_counts':dict(route_kind),'human_dispositions':0}
 return out,summary
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('source',type=Path)
 parser.add_argument('--ledger',type=Path)
 parser.add_argument('--summary',type=Path)
 args=parser.parse_args();raw=args.source.read_bytes();led,s=prepare(json.loads(raw))
 payload={'source_sha256':hashlib.sha256(raw).hexdigest(),'scope':'navigation candidates, no rerun of full search, no AI exclusions or human decisions','lanes':s}
 if args.ledger: args.ledger.write_text(json.dumps(led,indent=2)+'\n')
 if args.summary: args.summary.write_text(json.dumps(payload,indent=2)+'\n')
 print(json.dumps(payload,indent=2))
