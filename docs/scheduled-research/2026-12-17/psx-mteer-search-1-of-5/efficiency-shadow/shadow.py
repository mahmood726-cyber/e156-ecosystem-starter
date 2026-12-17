#!/usr/bin/env python3
import datetime as dt, hashlib, json, pathlib, re, sys, time, urllib.parse as up, urllib.request as ur
import xml.etree.ElementTree as E
B='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
DATE='2024/03/02:2026/12/17[dp]'
A='("secondary mitral regurgitation"[tiab] OR "functional mitral regurgitation"[tiab] OR ("mitral regurgitation"[tiab] AND "heart failure"[tiab]))'
D='(MitraClip[tiab] OR "edge-to-edge"[tiab] OR TEER[tiab] OR PASCAL[tiab] OR "percutaneous repair"[tiab] OR "transcatheter mitral valve repair"[tiab])'
C='("medical therapy"[tiab] OR "medical treatment"[tiab] OR "guideline-directed"[tiab] OR GDMT[tiab])'
X='("randomized controlled trial"[pt] OR "controlled clinical trial"[pt] OR random*[tiab])'
Y='(randomized[ti] OR randomised[ti] OR trial[ti] OR "randomly assigned"[tiab] OR "randomly allocated"[tiab])'
G='("medical therapy alone"[tiab] OR "medical therapy only"[tiab:~0] OR "medical treatment alone"[tiab] OR "GDMT alone"[tiab] OR "GDMT only"[tiab:~0] OR "guideline-directed medical therapy alone"[tiab:~0] OR "optimal medical therapy alone"[tiab])'
Q={
'ordinary_overlap_comparator':f'{A} AND {D} AND {X} AND {DATE}',
'overlap_explicit_medical':f'{A} AND {D} AND {X} AND {G} AND {DATE}',
'two_speed_overlap':f'{A} AND {D} AND ({Y} OR ({X} AND {G})) AND {DATE}',
'all_years_safety_probe':f'{A} AND {D} AND {X} AND {G}',
}
ANCHORS={'COAPT':'30280640','MITRA-FR':'30145927','RESHAPE-HF2':'39216092'}
CONTROLS={'COAPT follow-up':'36876756','COAPT hospitalizations':'36357085','MITRA-FR follow-up':'31476260','EDGEFIRM design':'42503500','MATTERHORN boundary':'39216093'}
REGISTRIES={'NCT01626079':'COAPT','NCT01920698':'MITRA-FR','NCT02444338':'RESHAPE-HF2','NCT02371512':'MATTERHORN','DRKS00039479':'EDGEFIRM'}
MANUAL={**{v:k for k,v in ANCHORS.items()},'36876756':'COAPT','36357085':'COAPT','31476260':'MITRA-FR','42503500':'EDGEFIRM','39216093':'MATTERHORN'}
def get(path,params):
 url=B+path+'?'+up.urlencode(params)
 t=dt.datetime.now(dt.timezone.utc).isoformat()
 with ur.urlopen(ur.Request(url,headers={'User-Agent':'PSX-MTEER-Search/1.0'}),timeout=15) as r: data=r.read()
 time.sleep(.48)
 return data,{'url':url,'requested_utc':t,'response_sha256':hashlib.sha256(data).hexdigest()}
def search(q):
 raw,log=get('esearch.fcgi',{'db':'pubmed','term':q,'retmax':9999,'retmode':'json','sort':'pub date'})
 a=json.loads(raw)['esearchresult']; p=a['idlist']
 assert len(set(p))==len(p)==int(a['count'])
 return dict(log,query=q,ids=p,count=int(a['count']),translation=a['querytranslation'],warnings=a.get('warninglist',{}),errors=a.get('errorlist',{}))
def meta(ids):
 rows={}; receipts=[]
 for start in range(0,len(ids),72):
  b,l=get('efetch.fcgi',{'db':'pubmed','id':','.join(ids[start:start+72]),'retmode':'xml'})
  receipts.append(l)
  for arc in E.fromstring(b).findall('PubmedArticle'):
   pmid=arc.findtext('MedlineCitation/PMID')
   aa=arc.find('MedlineCitation/Article')
   info=[n.text or '' for n in aa.findall('DataBankList/DataBank/AccessionNumberList/AccessionNumber')]
   joined=' '.join(n.text or '' for n in aa.findall('Abstract/AbstractText'))
   reg=sorted(set(re.findall(r'\b(?:NCT|DRKS)\d{8}\b',' '.join(info)+' '+joined,re.I)))
   reg=[s.upper() for s in reg]
   pt=[n.text for n in aa.findall('PublicationTypeList/PublicationType')]
   xml_mail=aa.find('ArticleDate')
   rows[pmid]={'indexed_registries':info,'mentioned_registries':reg,'publication_types':pt}
 return rows, receipts
def ids(s):return sorted(s,key=int)
def main():
 d=json.loads(pathlib.Path(sys.argv[1]).read_text())
 base=set(d['pubmed_protected_ids'])
 old=set(d['focused']['review_first_ids'])
 out={'status':'shadow prioritization only, no exclusions or human screening','source_prior_review':'PMID 39918181, 2 September 2024 last search; 6-month overlap. Newer primary review exact cutoff not verified.','old_priority_count':len(old),'variants':{},'registry_families':REGISTRIES,'seed_primary_reports':ANCHORS,'diagnostic_controls':CONTROLS}
 for n,q in Q.items():
  out['variants'][n]=search(q);print(n,out['variants'][n]['count'],flush=True)
 union=old|set(ANCHORS.values())|set(CONTROLS.values())|set().union(*(set(v['ids']) for v in out['variants'].values()))
 m,rec=meta(ids(union));out['metadata_receipts']=rec
 known={}
 for i,v in m.items():
  tags={x.upper() for x in v['indexed_registries'] if re.fullmatch(r'(?:NCT|DRKS)\d{8}',x,re.I)}
  if i in MANUAL: known[i]={'family':MANUAL[i],'basis':'source-verified report control','secondary_mentions':sorted(set(v['mentioned_registries'])-tags)}
  elif len(tags)==1: known[i]={'family':REGISTRIES.get(next(iter(tags)),next(iter(tags))),'basis':'one structured registry cross-reference','secondary_mentions':sorted(set(v['mentioned_registries'])-tags)}
  else: known[i]={'family':None,'basis':'multiple registry links' if tags else 'no structured registry link','candidate_registry_mentions':v['mentioned_registries']}
 out['linkage']=known
 for n,v in out['variants'].items():
  z=set(v['ids']); c=z|set(ANCHORS.values())
  fam={known[i]['family'] for i in c if i in known and known[i]['family']}
  unresolved={i for i in c if i not in known or not known[i]['family']}
  v['assessment']={'with_prior_seeds_count':len(c),'new_to_protected_set':ids(c-base),'additional_to_old_priority':ids(c-old),'old_priority_not_first':ids(old-c),'query_recovers_controls':{k:i in z for k,i in {**ANCHORS,**CONTROLS}.items()},'linked_families':sorted(fam),'unlinked_report_ids':ids(unresolved),'family_first_cards':len(fam)+len(unresolved)}
 fam={known[i]['family'] for i in old if i in known and known[i]['family']}; unknown={i for i in old if i not in known or not known[i]['family']}
 out['old_priority_family_diagnostic']={'linked_families':len(fam),'unlinked_reports':len(unknown),'family_first_cards':len(fam)+len(unknown)}
 out['preserved_pubmed_ids']=ids(base|union)
 out['unresolved_metadata']=ids(union-set(m))
 pathlib.Path(sys.argv[2]).write_text(json.dumps(out,separators=(',',':'),ensure_ascii=False)+'\n')
 print('received',len(m),'of',len(union),'prior family cards',out['old_priority_family_diagnostic'],flush=True)
 for n,v in out['variants'].items():
  p=v['assessment'];print(n,p['with_prior_seeds_count'],p['family_first_cards'],p['query_recovers_controls'],'new',len(p['new_to_protected_set']),'warn',v['warnings'],flush=True)
if __name__=='__main__':main()
