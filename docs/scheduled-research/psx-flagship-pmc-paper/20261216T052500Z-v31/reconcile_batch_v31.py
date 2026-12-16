"""Private two-reader batch reconciliation; no approval or source closure.
Use explicit ledger-bound exports, never infer missing decisions or identity.
"""
import argparse, json
from pathlib import Path
from reconcile import canonical, digest, normalized_name, reconcile_files, strict_json, priority
P = Path(__file__).resolve().parent
LEDGERS = ('evidence_ledger.json', 'supplement_ledger_v23.json', 'supplement_ledger_v25.json', 'supplement_ledger_v26.json', 'supplement_ledger_v27.json', 'supplement_ledger_v28.json', 'supplement_ledger_v29.json', 'supplement_ledger_v31.json')
# Historical candidate agreement cannot resolve these later source questions.
HOLDS = {'r-hr': ('s23-version','s28-version','s31-final-table'), 'r-time': ('s23-version','s28-version','s31-final-table'), 'r-anal': ('s27-labels',), 'r-rand': ('s23-legacy',), 'r-pico': ('s23-hfh-window','s23-lvef-change','s31-eligibility'), 'c-followup': ('s25-flow','s25-withdraw','s25-deaths'), 'm-followup': ('s26-baseline','s26-24month','s26-duplicate'), 'gap-v04-5': ('s29-achilles',), 's28-attraction': ('s29-attraction',)}

def assemble(pairs, root=P):
    """pairs maps ledger filename to [reader1 path, reader2 path]; omit unreviewed ledgers."""
    if not isinstance(pairs, dict) or set(pairs)-set(LEDGERS):
        raise ValueError('Unexpected ledger')
    manifest = strict_json((root/'review_manifest_v31.json').read_bytes())
    if tuple(manifest) != LEDGERS:
        raise ValueError('Unexpected manifest roster')
    rows, receipts, names, seen = [], {}, None, set()
    for name in LEDGERS:
        raw = (root/name).read_bytes()
        if digest(raw) != manifest[name]:
            raise ValueError('Ledger version mismatch: '+name)
        ledger = strict_json(raw)
        for f in ledger:
            item = dict(f); claimed = item.pop('field_sha256')
            if f['id'] in seen or digest(canonical(item)) != claimed:
                raise ValueError('Duplicate or invalid field')
            seen.add(f['id'])
        if name in pairs:
            pair = pairs[name]
            if not isinstance(pair, list) or len(pair)!=2 or not all(isinstance(x,str) for x in pair):
                raise ValueError('Expected two explicit reviewer files')
            result = reconcile_files(*pair, root/name)
            if names is None: names = result['reviewers']
            if names != result['reviewers']:
                raise ValueError('Use the same distinct reviewer pair, in the same order, across ledgers')
            receipts[name] = result['input_records']
            for row in result['fields']: rows.append(dict(row, ledger=name))
        else:
            for f in ledger:
                rows.append(dict(id=f['id'], ledger=name, status='no_pair_received', priority=priority(f), candidate=f['candidate'], source_status=f['status'], source_url=f['url'], source_locator=f['locator'], field_sha256=f['field_sha256'], reader1_record=None, reader2_record=None))
    for row in rows:
        deps = HOLDS.get(row['id'], ())
        if any(d not in seen for d in deps): raise ValueError('Unknown hold dependency')
        row['later_open_source_questions'] = list(deps)
        if deps and row['status']=='concordant_candidate': row['status']='later_source_hold'
    queue = sorted((r['id'] for r in rows if r['status']!='concordant_candidate'),key=lambda id:next(r['priority'] for r in rows if r['id']==id))
    return dict(schema='psx-batch-review-v0.31', clinical_signoff=False, scientific_hold=True, ledger_count=len(LEDGERS), field_count=len(rows), received_pair_count=len(receipts), reviewers=names, input_records=receipts, fields=rows, adjudication_queue=queue, note='Private output: reviewer names, notes and timestamps may be identifying. Never archive populated exports publicly. Concordance does not close substantive source issues or establish complete searches.')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('pairs_json',help='Private JSON mapping ledger filenames to two export paths');parser.add_argument('output',help='Private output JSON path');a=parser.parse_args()
    result=assemble(strict_json(Path(a.pairs_json).read_bytes()));out=Path(a.output)
    with out.open('x') as f: json.dump(result,f,indent=2,ensure_ascii=False)
    print('Scientific HOLD;',result['received_pair_count'],'ledger pairs;',len(result['adjudication_queue']),'unresolved fields')
