#!/usr/bin/env python3
"""M-TEER search-only checkpoint. No screening or exclusions."""
import datetime as dt, hashlib, json, pathlib, re, sys, time
import urllib.parse as up, urllib.request as ur, xml.etree.ElementTree as ET
D=pathlib.Path(__file__).parent
N='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
CT='https://clinicaltrials.gov/api/v2/studies'
Q1='("Mitral Valve Insufficiency"[Mesh] OR mitral[tiab]) AND (MitraClip[tiab] OR "Mitra Clip"[tiab] OR "edge-to-edge"[tiab] OR "edge to edge"[tiab] OR TEER[tiab] OR PASCAL[tiab] OR "transcatheter mitral valve repair"[tiab] OR "percutaneous mitral valve repair"[tiab] OR "percutaneous mitral-valve repair"[tiab])'
SEEDS='(COAPT[tiab] OR "MITRA-FR"[tiab] OR MITRAFR[tiab] OR "RESHAPE-HF2"[tiab] OR "RESHAPE HF2"[tiab] OR MATTERHORN[tiab] OR NCT01626079[si] OR NCT01920698[si] OR NCT02444338[si] OR NCT02371512[si])'
SIGNAL='("Randomized Controlled Trial"[pt] OR "Controlled Clinical Trial"[pt] OR random*[tiab] OR "medical therapy"[tiab] OR "medical treatment"[tiab] OR placebo[tiab] OR "guideline-directed"[tiab] OR GDMT[tiab] OR "follow-up"[ti])'
CTQ='(mitral regurgitation OR mitral insufficiency) AND (MitraClip OR "Mitra Clip" OR PASCAL OR "edge-to-edge" OR "edge to edge" OR TEER OR "percutaneous mitral valve repair" OR "transcatheter mitral valve repair" OR COAPT OR MITRA-FR OR RESHAPE-HF2)'
CITATION_SEEDS=['30280640','30145927','31476260','39216092','36876756','39918181','41549691']
CONTROL={'30280640':'COAPT main','30145927':'MITRA-FR main','31476260':'MITRA-FR 24-month','39216092':'RESHAPE-HF2 main','36876756':'COAPT 5-year','36357085':'COAPT hospitalizations','39216093':'MATTERHORN surgery comparator'}
CTCONTROL={'NCT01626079':'COAPT','NCT01920698':'MITRA-FR','NCT02444338':'RESHAPE-HF2','NCT02371512':'MATTERHORN','NCT03706833':'CLASP IID/IIF device-versus-device boundary'}
def now(): return dt.datetime.now(dt.timezone.utc).isoformat()
def get(url,params):
 u=url+'?'+up.urlencode(params,doseq=True)
 for j in range(3):
  try:
   stamp=now()
   with ur.urlopen(ur.Request(u,headers={'User-Agent':'PSX-search-evidence/1.0'}),timeout=14) as r: data=r.read()
   time.sleep(.42)
   return data,{'request':u,'requested_utc':stamp,'response_sha256':hashlib.sha256(data).hexdigest()}
  except Exception:
   if j==2: raise
   time.sleep(1+j)
def pm(q):
 r,m=get(N+'esearch.fcgi',{'db':'pubmed','term':q,'retmax':9999,'retmode':'json','sort':'pub date'})
 x=json.loads(r)['esearchresult']; ids=x['idlist']
 assert len(ids)==len(set(ids))==int(x['count']), (q,len(ids),x['count'])
 return dict(m,query=q,count=len(ids),ids=ids,translation=x['querytranslation'],warnings=x.get('warninglist',{}),errors=x.get('errorlist',{}))
def ct(q):
 ids=[]; page=[]; token=None; total=None
 while True:
  p={'query.term':q,'countTotal':'true','pageSize':1000,'fields':'NCTId'}
  if token: p['pageToken']=token
  r,m=get(CT,p); x=json.loads(r); page.append(m)
  if total is None: total=x['totalCount']
  ids += [s['protocolSection']['identificationModule']['nctId'] for s in x.get('studies',[])]
  token=x.get('nextPageToken')
  if not token: break
 assert total==len(ids)==len(set(ids)) and all(re.fullmatch(r'NCT\d{8}',x) for x in ids)
 return {'query':q,'pages':page,'count':total,'ids':ids}
def cite(seed,link):
 r,m=get(N+'elink.fcgi',{'dbfrom':'pubmed','db':'pubmed','id':seed,'linkname':link,'retmode':'xml'})
 x=ET.fromstring(r)
 if x.find('.//ERROR') is not None: raise ValueError(x.findtext('.//ERROR'))
 assert x.findtext('./LinkSet/IdList/Id')==seed
 ids=[n.text for n in x.findall('./LinkSet/LinkSetDb/Link/Id')]
 return dict(m,ids=sorted(set(ids)),count=len(set(ids)))
def summaries(ids):
 result={}
 for i in range(0,len(ids),65):
  x,_=get(N+'esummary.fcgi',{'db':'pubmed','retmode':'json','id':','.join(ids[i:i+65])})
  r=json.loads(x)['result']
  for k in r['uids']: result[k]={'title':r[k].get('title'),'date':r[k].get('pubdate'),'source':r[k].get('source')}
 return result
def main():
 inp=pathlib.Path(sys.argv[1]); ao=pathlib.Path(sys.argv[2]); old=json.loads(inp.read_bytes())
 pin={i for k,v in old['baseline']['sets'].items() if k.startswith('pubmed') for i in v}
 cin={i for k,v in old['baseline']['sets'].items() if k.startswith('registry') for i in v}
 pin|=set(old['route']['checked_routes']['pubmed']['ids']);cin|=set(old['route']['checked_routes']['clinicaltrials_gov']['ids'])
 assert (len(pin),len(cin))==(4080,222)
 d={'study':'M-TEER for secondary mitral regurgitation','started_utc':now(),'status':'technical search; no human search sign-off or eligibility decisions','previous_route_counts':[len(pin),len(cin)],'inputs_sha256':hashlib.sha256(inp.read_bytes()).hexdigest(),'pubmed':{},'ctgov':{},'citations':{}}
 def dump(): ao.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
 for name,q in [('updated_priority','('+Q1+' AND '+SIGNAL+') OR '+SEEDS),('wide_synonyms',Q1+' OR '+SEEDS)]:
  d['pubmed'][name]=pm(q);dump(); print(name,d['pubmed'][name]['count'],flush=True)
 for name,q in [('wide_synonyms',CTQ),('direct_registry_controls',' OR '.join(CTCONTROL))]:
  d['ctgov'][name]=ct(q);dump(); print(name,d['ctgov'][name]['count'],flush=True)
 cit=set()
 for seed in CITATION_SEEDS:
  d['citations'][seed]={}
  for way,link in [('backward','pubmed_pubmed_refs'),('forward','pubmed_pubmed_citedin')]:
   try: r=cite(seed,link);cit.update(r['ids'])
   except Exception as e: r={'error':str(e),'seed':seed,'linkname':link}
   d['citations'][seed][way]=r
  dump(); print('citations',seed,[(k,v.get('count',v.get('error'))) for k,v in d['citations'][seed].items()],flush=True)
 psearch=set().union(*(set(x['ids']) for x in d['pubmed'].values()))
 rsearch=set().union(*(set(x['ids']) for x in d['ctgov'].values()))
 punion=pin|psearch|cit|set(CITATION_SEEDS)
 cunion=cin|rsearch
 # Keep all historical and additive hits; priorities are labels, not filters.
 prio=set(d['pubmed']['updated_priority']['ids'])|set(old['baseline']['sets']['pubmed_priority'])|set(CONTROL)
 assert pin<=punion and cin<=cunion and prio<=punion
 d['control_checks']={'pmids':{k:{'family':v,'in_wide':k in d['pubmed']['wide_synonyms']['ids'],'in_priority_query':k in d['pubmed']['updated_priority']['ids'],'in_union':k in punion} for k,v in CONTROL.items()},'ncts':{k:{'family':v,'in_wide':k in d['ctgov']['wide_synonyms']['ids'],'in_union':k in cunion} for k,v in CTCONTROL.items()}}
 d['inventory']={'pubmed_ids':sorted(punion,key=int),'registry_ids':sorted(cunion),'pubmed_priority_ids':sorted(prio,key=int),'pubmed_prior_not_in_new_wide':sorted(pin-set(d['pubmed']['wide_synonyms']['ids']),key=int),'registry_prior_not_in_new_wide':sorted(cin-set(d['ctgov']['wide_synonyms']['ids'])),'new_citation_only':sorted(cit-pin-psearch,key=int),'new_query_only':sorted(psearch-pin-cit,key=int),'new_registry':sorted(cunion-cin)}
 dump()
 new=set(d['inventory']['new_citation_only'])
 try:
  # Collect identifiers and bibliographic metadata only, and keep the audit recent group separate.
  recent=pm('(2025/01/01:2026/12/17[dp]) AND (mitral[tiab] AND (MitraClip[tiab] OR "edge-to-edge"[tiab] OR TEER[tiab] OR PASCAL[tiab])) AND '+SIGNAL)
  d['pubmed_recent_audit']=recent
  d['new_citation_only_recent_intersection']=sorted(new&set(recent['ids']),key=int)
  d['citation_recent_extra_metadata']=summaries(d['new_citation_only_recent_intersection'])
 except Exception as e: d['recent_citation_diagnostic_error']=str(e)
 d['closed_utc']=now();dump()
if __name__=='__main__':main()
