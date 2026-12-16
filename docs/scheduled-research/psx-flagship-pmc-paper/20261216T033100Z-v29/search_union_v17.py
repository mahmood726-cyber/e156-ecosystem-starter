"""Replay selected complete search receipts; assemble per-database ID unions.
This is integrity checking, not authentication, comprehensive retrieval or screening.
Only explicit selected receipt paths are accepted; no silent use of older searches.
"""
import argparse, csv, hashlib, json, re
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from search import ROOT, CT
from search_intake_v08 import PLANS, intake

BENCHMARKS={'PubMed':{'30280640','31476260','39216092'},'ClinicalTrials.gov':{'NCT01626079','NCT01920698','NCT02444338'}}
def digest(raw): return hashlib.sha256(raw).hexdigest()
def require(condition,message):
    if not condition: raise ValueError(message)
def valid_ids(ids,db):
    pattern=r'[1-9][0-9]*' if db=='PubMed' else r'NCT[0-9]{8}'
    require(isinstance(ids,list) and all(isinstance(x,str) and re.fullmatch(pattern,x) for x in ids),'invalid ID list')
    require(len(ids)==len(set(ids)),'duplicate ID within export')
def replay(path):
    path=Path(path); raw=path.read_bytes(); r=json.loads(raw); d=path.parent
    if r.get('schema')=='psx-search-import-v1':
        plan=r['metadata']['plan']; db,_=PLANS[plan]
        reconstructed=intake((d/'raw_export').read_bytes(),r['metadata'])
        require(reconstructed==r,'operator receipt does not match raw export')
        ids=r['ids']; mode='operator_export_count_consistent_unverified'
    else:
        plan=r['name']; db,q=PLANS[plan]
        require(r.get('retrieval_schema')=='psx-api-v2' and r.get('status')=='complete','not a complete supported API receipt')
        kind='pubmed' if db=='PubMed' else 'ct'
        require(r.get('kind')==kind and r.get('query')==q,'receipt query or kind mismatch')
        reqs=r['requests']; require(bool(reqs),'no raw pages'); ids=[]; next_token=None; seen=set(); count=None
        for i,entry in enumerate(reqs):
            base=ROOT if db=='PubMed' else CT
            u=urlsplit(entry['url']); b=urlsplit(base)
            require((u.scheme,u.netloc,u.path)==(b.scheme,b.netloc,b.path),'unexpected API endpoint')
            params=parse_qs(u.query,keep_blank_values=True)
            if db=='PubMed':
                expected={'db':['pubmed'],'term':[q],'retmode':['json'],'retstart':['0'],'retmax':['10000']}
                require(len(reqs)==1,'PubMed requires one snapshot')
            else:
                expected={'format':['json'],'countTotal':['true'],'pageSize':['100'],'query.cond':['mitral regurgitation'],'query.intr':[q],'filter.advanced':['AREA[StudyType]INTERVENTIONAL']}
                if i: require(bool(next_token),'unexpected page after terminal page'); expected['pageToken']=[next_token]
            require(params==expected,'API parameters differ from protocol')
            require(entry['file']==f'page-{i}.json' and entry.get('http_status')==200 and not entry.get('error'),'invalid page receipt')
            page=(d/entry['file']).read_bytes(); require(digest(page)==entry['sha256'],'raw page hash mismatch'); p=json.loads(page)
            if db=='PubMed':
                v=p['esearchresult']; count=int(v['count'])
                require(0<=count<=10000 and int(v['retstart'])==0 and not v.get('warninglist') and not v.get('errorlist'),'ESearch warning/error/limit')
                require(r.get('query_translation')==v.get('querytranslation'),'query translation mismatch')
                ids=v['idlist']
            else:
                n=p.get('totalCount'); count=n if i==0 else count
                require(type(count) is int and count>=0 and (n is None or n==count),'missing/unstable registry count')
                ids.extend(x['protocolSection']['identificationModule']['nctId'] for x in p['studies'])
                next_token=p.get('nextPageToken'); require(not next_token or next_token not in seen,'repeated page token')
                if next_token: seen.add(next_token)
        require(not next_token,'missing registry continuation page')
        require(type(count) is int and r['count']==count==len(ids),'raw count mismatch')
        require(r['ids']=='ids.txt','unexpected ID filename'); mode='api_receipt_replayed_locally'
    valid_ids(ids,db)
    require(type(r['count']) is int and r['count']==len(ids),'receipt count mismatch')
    expected_bytes=('\n'.join(ids)+'\n').encode(); saved=(d/'ids.txt').read_bytes()
    require(saved==expected_bytes and digest(saved)==r['ids_sha256'],'ID bytes or hash mismatch')
    return {'plan':plan,'db':db,'ids':ids,'mode':mode,'receipt_sha256':digest(raw),'receipt_path':str(path)}
def assemble(paths):
    require(len(paths)==len(PLANS),'select exactly one receipt per search plan')
    runs=[replay(p) for p in paths]; require({r['plan'] for r in runs}==set(PLANS),'missing or duplicate plan')
    membership={}
    for r in runs:
        for uid in r['ids']: membership.setdefault((r['db'],uid),[]).append(r['plan'])
    rows=[{'database':db,'record_id':uid,'search_plans':';'.join(sorted(plans)),'screening_status':'not screened'} for (db,uid),plans in sorted(membership.items())]
    stats={}
    for db,known in BENCHMARKS.items():
        found={x['record_id'] for x in rows if x['database']==db}; total=sum(len(r['ids']) for r in runs if r['db']==db)
        stats[db]={'query_occurrences':total,'unique_database_ids':len(found),'within_database_duplicate_occurrences':total-len(found),'benchmark_ids_missing':sorted(known-found)}
    return rows,{'status':'search_receipt_integrity_checked_not_screened','plans':[{k:v for k,v in r.items() if k!='ids'}|{'count':len(r['ids'])} for r in runs],'per_database':stats,'cross_database_trial_deduplication':'not performed','formal_prisma_counts':None,'known_item_check':'descriptive benchmark only; not sensitivity validation','source_authentication':'not established by local hashes'}
def main():
    p=argparse.ArgumentParser();p.add_argument('receipts',nargs=4);p.add_argument('--out',required=True);a=p.parse_args()
    rows,summary=assemble(a.receipts);out=Path(a.out);out.mkdir(parents=True,exist_ok=False)
    with (out/'record_queue.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['database','record_id','search_plans','screening_status']);w.writeheader();w.writerows(rows)
    (out/'search_union_receipt.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
