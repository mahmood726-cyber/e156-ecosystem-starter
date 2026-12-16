"""Two-reader concordance and provenance-preserving handoff; never clinical sign-off."""
import json, hashlib, sys, pathlib, datetime, unicodedata
P=pathlib.Path(__file__).parent

def digest(raw): return hashlib.sha256(raw).hexdigest()
def canonical(obj): return json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def strict_json(raw):
    def pairs(items):
        out={}
        for key,val in items:
            if key in out: raise ValueError('Duplicate JSON key: '+key)
            out[key]=val
        return out
    def bad_constant(s): raise ValueError('Invalid JSON constant: '+s)
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=bad_constant)

def normalized_name(n):
    if not isinstance(n,str): raise ValueError('Reviewer name must be text')
    return ' '.join(unicodedata.normalize('NFKC',n).casefold().split())

def timestamp(value):
    if not isinstance(value,str): raise ValueError('Missing decision timestamp')
    dt=datetime.datetime.fromisoformat(value.replace('Z','+00:00'))
    if dt.tzinfo is None: raise ValueError('Missing time offset')
    return dt

# Operational priorities, not protocol changes or scientific certainty ratings.
PRIMARY_IDS={'c-pico','c-registry','c-rand','c-time','c-hr','c-model','c-followup','c-sap','c-fda-pop','c-fda-hr','c-fda-vital','m-pico','m-rand','m-anal','m-time','m-hr','m-model','m-followup','m-deviation','m-design-2015','r-pico','r-anal','r-rand','r-time','r-hr','r-arm-check','r-endpoint-change','r-crossovers','r-horizon','r-sequence','r-consent-horizon','r-flow-lead','r-horizon-compare','r-hra-hf2'}

def priority(f):
    if f['id'] in PRIMARY_IDS or 'eligibility/missing-evidence' in f['status']: return 'P1: primary result / eligibility'
    return 'P2: contextual or secondary-source evidence'

def reconcile(a,b,raw):
    ledger=strict_json(raw);version=digest(raw); expected={f['id']:f for f in ledger}
    if len(expected)!=len(ledger): raise ValueError('Duplicate ledger field ID')
    for f in ledger:
        tmp=dict(f); claimed=tmp.pop('field_sha256')
        if digest(canonical(tmp))!=claimed: raise ValueError('Invalid ledger field hash')
    readers=[]
    for obj in (a,b):
        if not isinstance(obj,dict) or obj.get('schema')!='psx-review-v0.16' or obj.get('project')!='PSX-MTEER-01' or obj.get('ledger_sha256')!=version:raise ValueError('Wrong project/schema/ledger version')
        original=obj.get('reviewer','');n=normalized_name(original)
        if not n:raise ValueError('Missing reviewer')
        d={}; decisions=obj.get('decisions')
        if not isinstance(decisions,list):raise ValueError('Missing decision list')
        for x in decisions:
            if not isinstance(x,dict):raise ValueError('Decision must be object')
            id=x.get('id')
            if not isinstance(id,str) or id not in expected or id in d or x.get('field_sha256')!=expected[id]['field_sha256']:raise ValueError('Unknown, duplicate or altered field')
            dec=x.get('decision');note=x.get('note','')
            if not isinstance(note,str) or dec not in (None,'agree','disagree','unsure') or (dec in ('disagree','unsure') and not note.strip()):raise ValueError('Invalid decision or missing reason')
            if dec: timestamp(x.get('time_utc'))
            d[id]={'decision':dec,'note':note,'time_utc':x.get('time_utc'),'field_sha256':x['field_sha256']}
        readers.append((n,d,original,digest(canonical(obj))))
    if readers[0][0]==readers[1][0]:raise ValueError('Distinct reviewers required')
    rows=[]
    for id,f in expected.items():
        records=[r[1].get(id) for r in readers]; a,b=[r.get('decision') if r else None for r in records]
        status='concordant_candidate' if a==b=='agree' else 'pending_or_disputed'
        if status=='concordant_candidate' and f['status']!='source supported; human pending':status='source_issue_still_open'
        rows.append(dict(id=id,reader1=a,reader2=b,status=status,priority=priority(f),field_sha256=f['field_sha256'],source_status=f['status'],source_url=f['url'],source_locator=f['locator'],candidate=f['candidate'],reader1_record=records[0],reader2_record=records[1]))
    queue=sorted([r['id'] for r in rows if r['status']!='concordant_candidate'],key=lambda id: (priority(expected[id]), list(expected).index(id)))
    return {'schema':'psx-reconciliation-v0.19','ledger_sha256':version,'reviewers':[x[0] for x in readers],'input_records':[{'reviewer_as_entered':x[2],'canonical_json_sha256':x[3]} for x in readers],'fields':rows,'adjudication_queue':queue,'clinical_signoff':False,'note':'Concordance does not replace adjudication or authentication; search and source gates remain separate. Reviewer notes and timestamps preserved, not independently authenticated. A concordant candidate is not proof of correct extraction.'}

def reconcile_files(a_path,b_path,ledger_path):
    raw=[pathlib.Path(p).read_bytes() for p in (a_path,b_path)]
    out=reconcile(*[strict_json(x) for x in raw],pathlib.Path(ledger_path).read_bytes())
    for entry,data in zip(out['input_records'],raw):entry['original_file_sha256']=digest(data)
    return out

if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('Usage: python reconcile.py reader1.json reader2.json')
    print(json.dumps(reconcile_files(*sys.argv[1:],P/'evidence_ledger.json'),indent=2,ensure_ascii=False))
