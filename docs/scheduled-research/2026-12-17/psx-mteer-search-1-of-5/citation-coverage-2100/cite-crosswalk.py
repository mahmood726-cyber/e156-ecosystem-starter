import urllib.request as u,urllib.parse as p,urllib.error as er,json,datetime,hashlib,time
from pathlib import Path
ids=json.loads(Path('oa.json').read_text()); rows={}; receipts=[]
for start in range(0,len(ids),35):
 batch=ids[start:start+35]
 url='https://api.openalex.org/works?'+p.urlencode({'filter':'openalex:'+'|'.join(batch),'per-page':len(batch),'select':'id,ids,publication_date,type'})
 try:
  t=datetime.datetime.now(datetime.timezone.utc).isoformat()
  with u.urlopen(url,timeout=18) as r:b=r.read()
  d=json.loads(b)
  assert not (set(x['id'].rsplit('/',1)[-1] for x in d['results'])-set(batch))
  receipts.append({'url':url,'utc':t,'sha256':hashlib.sha256(b).hexdigest(),'ids_requested':batch,'count':len(d['results'])})
  for x in d['results']:rows[x['id'].rsplit('/',1)[-1]]=x
  time.sleep(.6)
 except Exception as e:
  receipts.append({'url':url,'ids_requested':batch,'error':str(e)})
  break
Path('oa-crosswalk.json').write_text(json.dumps({'requested_openalex_ids':ids,'records':rows,'requests':receipts,'unresolved_ids':sorted(set(ids)-set(rows))},separators=(',',':'))+'\n')
print('total',len(ids),'resolved',len(rows),'with PMIDs',sum('pmid'in d['ids'] for d in rows.values()),'errors',[r['error'] for r in receipts if 'error'in r],flush=True)
