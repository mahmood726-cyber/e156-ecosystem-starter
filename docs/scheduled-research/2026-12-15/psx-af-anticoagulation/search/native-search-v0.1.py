"""Private PSX AF protocol v1.0 capture. No screening or inclusion decisions."""
import datetime as dt, hashlib, json, pathlib, sys, time, urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET
AF='("Atrial Fibrillation"[Mesh] OR "atrial fibrillation"[tiab] OR "atrial arrhythmia"[tiab] OR AF[tiab])'
AB='("Catheter Ablation"[Mesh] OR ablat*[tiab] OR "pulmonary vein isolation"[tiab] OR PVI[tiab])'
P1='("Anticoagulants"[Mesh] OR anticoagula*[tiab] OR antithrombotic*[tiab] OR DOAC*[tiab] OR NOAC*[tiab] OR warfarin[tiab] OR dabigatran[tiab] OR rivaroxaban[tiab] OR apixaban[tiab] OR edoxaban[tiab] OR aspirin[tiab])'
P2='(discontinu*[tiab] OR withdraw*[tiab] OR cessat*[tiab] OR stopp*[tiab] OR interrupt*[tiab] OR continu*[tiab] OR "off OAC"[tiab] OR "on OAC"[tiab])'
C1='(ablation OR pulmonary vein isolation) AND (anticoagulation OR anticoagulant OR antithrombotic OR aspirin OR dabigatran OR rivaroxaban OR apixaban OR edoxaban OR warfarin)'
C2='(ablation OR pulmonary vein isolation) AND (discontinuation OR withdrawal OR cessation OR stopping OR interruption OR continuation)'
NC='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
CT='https://clinicaltrials.gov/api/v2/studies'
def utc(): return dt.datetime.now(dt.timezone.utc).isoformat()
def require(ok,msg):
    if not ok: raise ValueError(msg)
def capture(root):
    def get(tag,base,params):
        url=base+'?'+urllib.parse.urlencode(params) if params else base
        entry={'tag':tag,'url':url,'started_utc':utc(),'http_status':None,'sha256':None}
        try:
            with urllib.request.urlopen(url,timeout=20) as response:
                entry['http_status']=response.status; raw=response.read()
            path=root/(tag+'.raw'); path.write_bytes(raw)
            entry.update(file=path.name,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
            return raw
        except urllib.error.HTTPError as e:
            entry['http_status']=e.code; raw=e.read(); path=root/(tag+'.error.raw'); path.write_bytes(raw)
            entry.update(file=path.name,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),error=str(e)); raise
        except Exception as e:
            entry['error']=repr(e); raise
        finally:
            entry['ended_utc']=utc()
            with (root/'requests.jsonl').open('a') as out: out.write(json.dumps(entry)+'\n')
            time.sleep(.4)
    return get

def pubmed(get,label,term):
    obj=json.loads(get(label+'-esearch',NC+'esearch.fcgi',dict(db='pubmed',term=term,retmode='json',retmax=0,usehistory='y')))['esearchresult']
    require(not obj.get('errorlist') and not obj.get('ERROR'),'ESearch error')
    n=int(obj['count']); require(n<=10000,'PubMed 10,000 limit: needs documented partition, not truncation')
    ids=[]
    for start in range(0,n,200):
        raw=get(f'{label}-efetch-{start}',NC+'efetch.fcgi',dict(db='pubmed',query_key=obj['querykey'],WebEnv=obj['webenv'],retstart=start,retmax=200,retmode='xml'))
        page=ET.fromstring(raw); require(page.tag=='PubmedArticleSet' and page.find('.//ERROR') is None,'Invalid EFetch XML')
        batch=[e.text for e in page.findall('./PubmedArticle/MedlineCitation/PMID')+page.findall('./PubmedBookArticle/BookDocument/PMID')]
        require(len(batch)==min(200,n-start) and all(batch),'Incomplete EFetch page'); ids.extend(batch)
    require(len(set(ids))==n,'Duplicate/missing PMIDs')
    return {'count':n,'ids':ids,'translation':obj.get('querytranslation'),'warnings':obj.get('warninglist')}

def registry(get,label,term):
    params={'query.cond':'atrial fibrillation','query.term':term,'pageSize':100,'countTotal':'true','format':'json'}
    ids=[]; tokens=set(); page=0; total=None
    while True:
        obj=json.loads(get(f'{label}-{page}',CT,params.copy()))
        if page==0: total=int(obj['totalCount'])
        ids.extend(s['protocolSection']['identificationModule']['nctId'] for s in obj['studies'])
        token=obj.get('nextPageToken')
        if not token: break
        require(token not in tokens,'Repeated page token'); tokens.add(token)
        params['pageToken']=token; params.pop('countTotal',None); page+=1
    require(len(ids)==len(set(ids))==total,'Registry count/unique mismatch')
    return {'count':total,'ids':ids,'pages':page+1}

def run(root):
    root.mkdir(parents=True,exist_ok=False); get=capture(root); result={}
    for label,fn,term in [('P1',pubmed,' AND '.join([AF,AB,P1])),('P2',pubmed,' AND '.join([AF,AB,P2])),('C1',registry,C1),('C2',registry,C2)]:
        try: result[label]={'status':'retrieved',**fn(get,label,term)}
        except Exception as e: result[label]={'status':'blocked','error':repr(e),'count':None}
        (root/'status.json').write_text(json.dumps(result,indent=2))
    return result
if __name__=='__main__':
    print(json.dumps(run(pathlib.Path(sys.argv[1])),indent=2))
