"""Offline intake of operator-exported search records; not proof of independent retrieval.
Only raw PMID text / NBIB or registry CSV are supported. Refuses partial, duplicate,
invalid identifiers and missing provenance. No claim of full screening or PRISMA completeness.
"""
import argparse,csv,datetime as dt,hashlib,io,json,re
from pathlib import Path
from search import Q1,Q2
CT1='MitraClip OR edge-to-edge repair OR transcatheter mitral valve repair'
CT2='MitraClip OR PASCAL OR TEER OR edge-to-edge repair OR edge to edge repair OR transcatheter mitral valve repair'
PLANS={'pubmed-original':('PubMed',Q1),'pubmed-expanded':('PubMed',Q2),'ctgov-original':('ClinicalTrials.gov',CT1),'ctgov-expanded':('ClinicalTrials.gov',CT2)}
def intake(raw,meta):
    plan=meta.get('plan'); db,q=PLANS[plan]
    if meta.get('platform')!=db or meta.get('query')!=q:raise ValueError('Platform/query does not match protocol plan; record a separate amendment for changed search')
    if db=='ClinicalTrials.gov' and (meta.get('condition')!='mitral regurgitation' or meta.get('filter')!='AREA[StudyType]INTERVENTIONAL'):raise ValueError('Registry condition/filter mismatch')
    if not isinstance(meta.get('operator'),str) or not meta['operator'].strip():raise ValueError('Missing operator')
    if not isinstance(meta.get('search_url'),str) or not meta['search_url'].startswith(('https://pubmed.ncbi.nlm.nih.gov/','https://clinicaltrials.gov/')):raise ValueError('Missing official search URL')
    if db=='PubMed' and not meta['search_url'].startswith('https://pubmed.ncbi.nlm.nih.gov/') or db=='ClinicalTrials.gov' and not meta['search_url'].startswith('https://clinicaltrials.gov/'):raise ValueError('Wrong platform URL')
    when=dt.datetime.fromisoformat(meta['searched_at'].replace('Z','+00:00'))
    if when.tzinfo is None:raise ValueError('Timezone required')
    count=meta['displayed_count']
    if type(count) is not int or count<0:raise ValueError('Invalid displayed count')
    text=raw.decode('utf-8-sig');fmt=meta['format']
    if db=='PubMed' and fmt=='pmid-lines': ids=[x.strip() for x in text.splitlines() if x.strip()]
    elif db=='PubMed' and fmt=='nbib':
        records=re.split(r'\r?\n\s*\r?\n',text.strip()) if text.strip() else []
        ids=[]
        for record in records:
            matches=re.findall(r'^PMID\s*-\s*(\d+)\s*$',record,re.M)
            if len(matches)!=1:raise ValueError('Each NBIB record must contain one PMID')
            ids.extend(matches)
    elif db=='ClinicalTrials.gov' and fmt=='ctgov-csv':
        reader=csv.DictReader(io.StringIO(text)); headers=reader.fieldnames or []
        if 'NCT Number' not in headers:raise ValueError('Missing NCT Number header')
        ids=[(r.get('NCT Number') or '').strip() for r in reader]
    else:raise ValueError('Unsupported export format for platform')
    pattern=r'[1-9][0-9]*' if db=='PubMed' else r'NCT[0-9]{8}'
    if any(not re.fullmatch(pattern,x) for x in ids):raise ValueError('Invalid identifier')
    if len(ids)!=len(set(ids)) or len(ids)!=count:raise ValueError('Duplicate IDs or incomplete export compared with stated count')
    if count==0 and not meta.get('zero_results_confirmed'):raise ValueError('Zero results requires explicit operator confirmation')
    return dict(schema='psx-search-import-v1',status='operator_export_count_consistent_unverified',metadata=meta,raw_sha256=hashlib.sha256(raw).hexdigest(),ids=ids,ids_sha256=hashlib.sha256(('\n'.join(ids)+'\n').encode()).hexdigest(),count=count,independently_verified=False,screening_complete=False,prisma_ready=False)
def main():
    p=argparse.ArgumentParser();p.add_argument('export');p.add_argument('metadata');p.add_argument('output_directory');a=p.parse_args(); raw=Path(a.export).read_bytes();meta=json.loads(Path(a.metadata).read_text());r=intake(raw,meta);out=Path(a.output_directory);out.mkdir(parents=True,exist_ok=False);(out/'raw_export').write_bytes(raw);(out/'receipt.json').write_text(json.dumps(r,indent=2));(out/'ids.txt').write_text('\n'.join(r['ids'])+'\n');print(r['status'],r['count'])
if __name__=='__main__':main()
