"""Private CT.gov snapshot guard; not authentication or completeness.
Usage: python snapshot-guard-v0.1.py NEW_DIRECTORY
Place beside the unchanged native-search-v0.1.py. Separate receipt namespace.
"""
import datetime as dt
import hashlib
import importlib.util
import json
import pathlib
import re
import sys
import tempfile
import unittest

VERSION = 'https://clinicaltrials.gov/api/v2/version'

def stamp(value, allow_naive=False):
    if not isinstance(value, str) or 'T' not in value:
        raise ValueError('invalid timestamp')
    t = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None:
        if not allow_naive:
            raise ValueError('receipt time must have offset')
        t = t.replace(tzinfo=dt.timezone.utc)
    return t.astimezone(dt.timezone.utc)

def read_log(path):
    return [json.loads(line) for line in path.read_text().splitlines()]

def audit(root):
    root = pathlib.Path(root)
    errors, versions, pages = [], {}, []
    try:
        entries = read_log(root / 'version' / 'requests.jsonl')
        if len(entries) != 2 or [x['tag'] for x in entries] != ['before', 'after']:
            raise ValueError('expected exactly one before and after receipt in order')
        for r in entries:
            tag = r['tag']; p = root / 'version' / (tag + '.raw')
            if r.get('url') != VERSION or r.get('http_status') != 200 or r.get('error') or r.get('file') != p.name or p.is_symlink():
                raise ValueError('invalid version receipt: ' + tag)
            raw = p.read_bytes()
            if hashlib.sha256(raw).hexdigest() != r.get('sha256') or len(raw) != r.get('bytes'):
                raise ValueError('version byte/hash mismatch: ' + tag)
            body = json.loads(raw)
            data_time = stamp(body['dataTimestamp'], allow_naive=True)
            if not isinstance(body['apiVersion'], str) or not body['apiVersion'].strip():
                raise ValueError('missing API version')
            start, end = stamp(r['started_utc']), stamp(r['ended_utc'])
            if start > end or data_time > end:
                raise ValueError('invalid version chronology')
            versions[tag] = dict(dataTimestamp=body['dataTimestamp'], apiVersion=body['apiVersion'], sha256=r['sha256'], started_utc=r['started_utc'], ended_utc=r['ended_utc'])
        before, after = versions['before'], versions['after']
        if any(before[k] != after[k] for k in ('dataTimestamp', 'apiVersion')):
            errors.append('registry dataset or API version changed during capture')
        lo, hi = stamp(before['ended_utc']), stamp(after['started_utc'])
        if lo > hi:
            errors.append('version receipts overlap or are reversed')
        capture = root / 'capture'
        entries = read_log(capture / 'requests.jsonl')
        status = json.loads((capture / 'status.json').read_text())
        seen = set()
        for i, r in enumerate(entries, 1):
            tag = r['tag']
            if not re.fullmatch(r'C[12]-[0-9]+', tag):
                continue
            pages.append({'line': i, 'tag': tag, 'sha256': r.get('sha256')})
            if tag in seen:
                errors.append('duplicate registry receipt: ' + tag)
            seen.add(tag)
            start, end = stamp(r['started_utc']), stamp(r['ended_utc'])
            if not lo <= start <= end <= hi:
                errors.append('registry receipt outside version bracket: ' + tag)
            if r.get('http_status') != 200 or r.get('error'):
                errors.append('failed registry receipt: ' + tag)
        for label in ('C1', 'C2'):
            s = status.get(label, {})
            n = s.get('pages')
            if s.get('status') != 'retrieved' or type(n) is not int or n < 1 or n > len(pages):
                errors.append('missing successful capture status: ' + label)
            elif {x for x in seen if x.startswith(label+'-')} != {f'{label}-{i}' for i in range(n)}:
                errors.append('registry receipt count/tag mismatch: ' + label)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        errors.append(repr(e))
    return dict(schema='psx-af-snapshot-guard-v0.1', versions=versions, registry_receipts=pages, errors=errors,
                snapshot_bracket_consistent=not errors, formal_search_complete=False, final_gate=False)

def run(root):
    root = pathlib.Path(root)
    spec = importlib.util.spec_from_file_location('native', pathlib.Path(__file__).with_name('native-search-v0.1.py'))
    native = importlib.util.module_from_spec(spec); spec.loader.exec_module(native)
    root.mkdir(parents=True, exist_ok=False)
    meta = root / 'version'; meta.mkdir(); get = native.capture(meta)
    def probe(tag):
        try: get(tag, VERSION, {})
        except Exception: pass  # native capture logs failures; audit fails closed
    probe('before')
    try: native.run(root / 'capture')
    finally: probe('after')
    result = audit(root)
    (root / 'snapshot-audit.json').write_text(json.dumps(result, indent=2))
    return result

class Tests(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.root = pathlib.Path(t.name)
        for d in ('version','capture'): (self.root/d).mkdir()
        def time(n): return f'2026-12-15T10:00:{n:02d}+00:00'
        self.time = time
        self.v = []
        for tag,n in [('before',0),('after',10)]:
            raw = json.dumps({'apiVersion':'test','dataTimestamp':'2026-12-15T09:00:00'}).encode()
            (self.root/'version'/(tag+'.raw')).write_bytes(raw)
            self.v.append(dict(tag=tag,url=VERSION,http_status=200,file=tag+'.raw',sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw),started_utc=time(n),ended_utc=time(n+1)))
        self.p = [dict(tag=l+'-0',http_status=200,started_utc=time(i),ended_utc=time(i+1)) for l,i in [('C1',2),('C2',4)]]
        self.s = {l:dict(status='retrieved',pages=1) for l in ('C1','C2')}
    def check(self, expected):
        for folder,rows in [('version',self.v),('capture',self.p)]:
            (self.root/folder/'requests.jsonl').write_text('\n'.join(map(json.dumps,rows)))
        (self.root/'capture'/'status.json').write_text(json.dumps(self.s))
        a = audit(self.root); self.assertEqual(a['snapshot_bracket_consistent'],expected,a); self.assertFalse(a['final_gate']); self.assertFalse(a['formal_search_complete'])
    def test_valid(self): self.check(True)
    def test_changed(self):
        raw = b'{"apiVersion":"test","dataTimestamp":"2026-12-15T09:30:00"}'
        (self.root/'version/after.raw').write_bytes(raw); self.v[1].update(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()); self.check(False)
    def test_hash(self): self.v[0]['sha256']='bad'; self.check(False)
    def test_missing(self): self.v.pop(); self.check(False)
    def test_outside(self): self.p[0]['started_utc']=self.time(0); self.check(False)
    def test_duplicate(self): self.p.append(self.p[0]); self.check(False)
    def test_failed(self): self.p[0]['http_status']=None; self.check(False)
    def test_missing_page(self): self.s['C1']['pages']=2; self.check(False)
    def test_naive_receipt_time(self): self.v[0]['started_utc']='2026-12-15T10:00:00'; self.check(False)
    def test_wrong_url(self): self.v[0]['url']='https://example.org'; self.check(False)

if __name__ == '__main__':
    if sys.argv[1:] == ['--test']: unittest.main(argv=[sys.argv[0]], verbosity=2)
    elif len(sys.argv)==3 and sys.argv[1]=='--audit': print(json.dumps(audit(sys.argv[2]), indent=2))
    else: print(json.dumps(run(sys.argv[1]), indent=2))
