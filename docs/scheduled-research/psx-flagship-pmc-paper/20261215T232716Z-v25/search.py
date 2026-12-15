"""Official API retrieval. Atomic success receipts; failed/partial retrieval never counted as complete."""
import re, json, urllib.parse, urllib.request, pathlib, datetime, hashlib, time
P=pathlib.Path(__file__).parent/'search'; P.mkdir(exist_ok=True)
def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
Q1='("Mitral Valve Insufficiency"[MeSH Terms] OR "mitral regurgitation"[tiab] OR "mitral insufficiency"[tiab]) AND (MitraClip[tiab] OR TEER[tiab] OR "edge-to-edge"[tiab] OR "transcatheter mitral valve repair"[tiab] OR "percutaneous mitral valve repair"[tiab])'
Q2='("Mitral Valve Insufficiency"[MeSH Terms] OR mitral regurgitat*[tiab] OR mitral insufficien*[tiab]) AND (MitraClip[tiab] OR "mitra clip"[tiab] OR PASCAL[tiab] OR TEER[tiab] OR TMVr[tiab] OR "edge-to-edge"[tiab] OR "edge to edge"[tiab] OR ((transcatheter[tiab] OR percutaneous[tiab]) AND mitral[tiab] AND repair[tiab]))'
ROOT='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi'; CT='https://clinicaltrials.gov/api/v2/studies'
def fetch(base,params,path,log):
    url=base+'?'+urllib.parse.urlencode(params); entry={'url':url,'started':stamp(),'file':path.name}; log.append(entry)
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'PSX review reproducibility pilot'}),timeout=12) as r: raw=r.read(); entry['http_status']=r.status
        path.write_bytes(raw); entry['sha256']=hashlib.sha256(raw).hexdigest(); return json.loads(raw)
    except Exception as e: entry['error']=repr(e); raise
    finally: entry['finished']=stamp()
def run(name,kind,query):
    run_dir=P/(name+'-'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ'));run_dir.mkdir();log=[]; receipt={'name':name,'status':'failed','requests':log,'ids':None,'count':None,'kind':kind,'query':query,'retrieval_schema':'psx-api-v2'}
    try:
        ids=[];count=None
        if kind=='pubmed':
            # A single ESearch response avoids unbound pagination across changing search snapshots.
            # NCBI caps PubMed ESearch at 10,000 IDs: fail closed above this limit.
            d=fetch(ROOT,{'db':'pubmed','term':query,'retmode':'json','retstart':0,'retmax':10000},run_dir/'page-0.json',log)['esearchresult']
            count=int(d['count'])
            if count<0 or count>10000 or d.get('errorlist') or d.get('warninglist'): raise ValueError('query warning/error or outside ESearch count limit; audit query or partition before completion')
            if int(d['retstart'])!=0: raise ValueError('nonzero response offset')
            receipt['query_translation']=d.get('querytranslation')
            ids=d['idlist']
            time.sleep(.35)
        else:
            token=None;seen=set();i=0
            while True:
                p={'format':'json','countTotal':'true','pageSize':100,'query.cond':'mitral regurgitation','query.intr':query,'filter.advanced':'AREA[StudyType]INTERVENTIONAL'}
                if token:p['pageToken']=token
                d=fetch(CT,p,run_dir/f'page-{i}.json',log);n=d.get('totalCount');count=n if i==0 else count
                if type(count) is not int or count<0 or (n is not None and n!=count):raise ValueError('missing or changed registry count')
                ids.extend(x['protocolSection']['identificationModule']['nctId'] for x in d['studies']);token=d.get('nextPageToken');i+=1
                if not token:break
                if token in seen:raise ValueError('repeated page token')
                seen.add(token)
        pattern=r'[1-9][0-9]*' if kind=='pubmed' else r'NCT[0-9]{8}'
        if type(count) is not int or count<0 or not all(isinstance(x,str) and re.fullmatch(pattern,x) for x in ids):raise ValueError('invalid count or identifier')
        if len(set(ids))!=count or len(ids)!=count:raise ValueError('ID/count mismatch')
        (run_dir/'ids.txt').write_text('\n'.join(ids)+'\n');receipt.update(status='complete',count=count,ids='ids.txt',ids_sha256=hashlib.sha256((run_dir/'ids.txt').read_bytes()).hexdigest())
    except Exception as e:receipt['error']=repr(e)
    finally:(run_dir/'receipt.json').write_text(json.dumps(receipt,indent=2));print(name,receipt['status'],receipt.get('error',receipt['count']))
    return receipt
if __name__=='__main__':
    for name,kind,query in [('pubmed-original','pubmed',Q1),('pubmed-expanded','pubmed',Q2),('ctgov-original','ct','MitraClip OR edge-to-edge repair OR transcatheter mitral valve repair'),('ctgov-expanded','ct','MitraClip OR PASCAL OR TEER OR edge-to-edge repair OR edge to edge repair OR transcatheter mitral valve repair')]:run(name,kind,query)
