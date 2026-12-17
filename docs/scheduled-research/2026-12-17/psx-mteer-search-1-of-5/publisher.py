from run import *
from concurrent.futures import ThreadPoolExecutor
jobs={
 'edgefirm':'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13412382/fullTextXML',
 'ammirabile':'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12794934/fullTextXML',
 'mixed_design_prior':'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13532097/fullTextXML',
 'coapt_ne_jm_5y':'https://www.nejm.org/doi/full/10.1056/NEJMoa2300213',
}
def f(kv):
 k,u=kv
 try:
  b,m=get(u,{})
  if 'fullTextXML' in u:
   e=ET.fromstring(b); refs=e.findall('.//back/ref-list/ref')
   assert refs, 'No reference list in returned XML'
   ids=[{'ids':{n.attrib.get('pub-id-type'):n.text for n in r.findall('.//pub-id') if n.text},'article_title':''.join(r.find('.//article-title').itertext()) if r.find('.//article-title') is not None else None} for r in refs]
  else:
   from bs4 import BeautifulSoup
   s=BeautifulSoup(b,'html.parser')
   doi_hdr=s.find('meta',attrs={'name':'citation_doi'})
   assert doi_hdr and '2300213' in doi_hdr.get('content',''), 'No article metadata verification'
   refs=s.select('[id^=ref-], [id^=bib]')
   ids=[{'ids':{'doi':n.get('href','').split('doi.org/')[-1]},'article_title':None} for r in refs for n in r.select('a[href*="doi.org/"]')]
   assert ids, 'No rendered references extracted'
  print(k,len(ids),flush=True);return k,dict(m,references=ids)
 except Exception as e: print(k,str(e),flush=True);return k,{'source':u,'error':str(e)}
with ThreadPoolExecutor(3) as ex: d=dict(ex.map(f,jobs.items()))
(D/'publisher-backward.json').write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
