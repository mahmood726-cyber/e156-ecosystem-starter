import json,hashlib,urllib.parse as up,urllib.request as ur,datetime as dt,pathlib
from concurrent.futures import ThreadPoolExecutor
D='https://clinicaltrials.gov/api/v2/studies'
base='(mitral regurgitation OR mitral insufficiency) AND (MitraClip OR PASCAL OR "edge-to-edge" OR TEER OR "percutaneous mitral valve repair")'
queries=dict(phenotype=base,randomized_priority=base+' AND AREA[DesignAllocation]RANDOMIZED',explicit_medical_priority=base+' AND AREA[DesignAllocation]RANDOMIZED AND ("medical therapy" OR GDMT OR "medical treatment" OR "no device")')
known=['NCT01626079','NCT01920698','NCT02444338','NCT02371512','NCT07414225','NCT03706833']
def one(kv):
 k,q=kv; params={'query.term':q,'countTotal':'true','pageSize':1000,'fields':'NCTId'}
 url=D+'?'+up.urlencode(params)
 stamp=dt.datetime.now(dt.timezone.utc).isoformat()
 try:
  with ur.urlopen(url,timeout=11) as r:b=r.read()
  a=json.loads(b);ids=[s['protocolSection']['identificationModule']['nctId'] for s in a.get('studies',[])]
  assert len(ids)==len(set(ids))==a['totalCount'] and not a.get('nextPageToken')
  return k,dict(url=url,query=q,requested_utc=stamp,response_sha256=hashlib.sha256(b).hexdigest(),ids=ids,count=len(ids),known_controls={i:i in ids for i in known})
 except Exception as e:return k,dict(url=url,query=q,requested_utc=stamp,error=str(e))
with ThreadPoolExecutor(2) as e: data=dict(e.map(one,queries.items()))
pathlib.Path('registry-shadow.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
for k,r in data.items(): print(k,r.get('count',r.get('error')),r.get('known_controls'))
