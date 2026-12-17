from run import *
from concurrent.futures import ThreadPoolExecutor
d=json.loads((D/'search-mteer.json').read_text()); a=json.loads((D/'extra-checks.json').read_text())
links=set(j for k,r in a.items() if k.startswith('openalex_cites_') for j in r.get('ref_work_urls',[]))
links=sorted(j.rsplit('/',1)[1] for j in links)
def cross(ids):
 r,m=get('https://api.openalex.org/works',{'filter':'openalex:'+'|'.join(ids),'per-page':len(ids),'select':'id,ids,publication_date'})
 return dict(m,requested_ids=ids,works=json.loads(r)['results'])
routes=[]  # Batch crosswalk rate-limited (HTTP 429); retain all original IDs.
pm_back={w['ids']['pmid'].rstrip('/').rsplit('/',1)[-1] for z in routes for w in z['works'] if w['ids'].get('pmid')}
assert all(x.isdigit() for x in pm_back)
old=d['inventory']; prior=set(old['pubmed_ids']); prior_ct=set(old['registry_ids'])
full=prior|pm_back|set(a['focused_first_read']['ids'])|{'42503500'}
ctf=prior_ct|set(a['drug_free_registry_control']['ids'])|{'NCT07414225'}
required={'30280640','30145927','31476260','39216092','36876756','36357085','39216093','42503500'}
q=set(a['focused_first_read']['ids']); priorities=q|required
drks={'DRKS00039479':{'source':'https://pmc.ncbi.nlm.nih.gov/articles/PMC13412382/','registry':'https://drks.de/search/en/trial/DRKS00039479','report':'42503500','role':'trial-design report and international registration; no results in design article'}}
assert required<=full and prior<=full and prior_ct<=ctf and priorities<=full
def sortedpm(x): return sorted(x,key=int)
inv={'search_scope':'M-TEER added to medical care vs medical care for secondary MR; retain atrial subtype, comparator and protocol boundary records, no eligibility verdict','technical_frozen_utc':now(),'human_search_review':'pending','sources':{'pubmed_ids':sortedpm(full),'clinicaltrials_gov_ids':sorted(ctf),'other_registry':drks,'citation_openalex_ids':links},'priority':{'label':'first reading only; all other records remain in inventory','pubmed_priority_ids':sortedpm(priorities),'priority_query_count':len(q),'required_outside_priority_query':sortedpm(required-q)},'counts':{'pubmed':len(full),'clinicaltrials_gov':len(ctf),'supplemental_registry':len(drks),'unique_openalex_backward_refs':len(links),'openalex_backward_mapped_to_pubmed':len(pm_back),'openalex_backward_added_to_pubmed':len(pm_back-prior),'openalex_backward_ids_not_in_crosswalk':len(set(links)-{w['id'].rsplit('/',1)[1] for z in routes for w in z['works']}),'main_query':d['pubmed']['wide_synonyms']['count'],'previous_checkpoint_pubmed':d['previous_route_counts'][0],'previous_checkpoint_registry':d['previous_route_counts'][1],'additional_ctgov_since_previous':len(ctf)-d['previous_route_counts'][1],'eligibility_human_decisions':0},'new_controls':{'EDGEFIRM':{'pubmed':'42503500','german_registry':'DRKS00039479','in_wide_pubmed':'42503500' in d['pubmed']['wide_synonyms']['ids'],'in_first_read':'42503500' in q},'STAR':{'clinicaltrials_gov':'NCT07414225','in_wide_clinicaltrials_gov':'NCT07414225' in d['ctgov']['wide_synonyms']['ids'],'recruitment_and_results':a['star_registry']}},'openalex_crosswalk':routes,'nonpubmed_openalex_works_retained':sorted(w['id'].rsplit('/',1)[1] for z in routes for w in z['works'] if not w['ids'].get('pmid'))}
(D/'frozen-inventory.json').write_text(json.dumps(inv,indent=2,ensure_ascii=False)+'\n')
print(inv['counts']);print(inv['priority']['required_outside_priority_query']);print(inv['new_controls']);print(a['drks_direct']);print('No PMID citation only except',(len(old['new_citation_only']),len(old['new_query_only'])));print('seed recent route',d.get('pubmed_recent_audit',{}).get('count'));print('warn',[(k,v['warnings'],v['errors']) for k,v in d['pubmed'].items()],a['focused_first_read']['warnings'],a['focused_first_read']['errors'])
