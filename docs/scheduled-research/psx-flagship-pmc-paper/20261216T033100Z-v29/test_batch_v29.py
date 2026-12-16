import copy,json,tempfile,unittest,shutil
from pathlib import Path
from reconcile import digest
from reconcile_batch_v29 import assemble,LEDGERS,P
class Batch29(unittest.TestCase):
    def export(self,root,name,reader):
        raw=(P/name).read_bytes()
        return dict(schema='psx-review-v0.16',project='PSX-MTEER-01',ledger_sha256=digest(raw),reviewer=reader,decisions=[dict(id=f['id'],field_sha256=f['field_sha256'],decision='agree',note='Synthetic only',time_utc='2026-12-16T03:00:00Z') for f in json.loads(raw)])
    def pair(self,tmp,name,readers=('Synthetic A','Synthetic B')):
        paths=[]
        for i,n in enumerate(readers):
            p=Path(tmp)/(name+str(i));p.write_text(json.dumps(self.export(tmp,name,n)));paths.append(str(p))
        return paths
    def test_no_exports(self):
        r=assemble({});self.assertEqual(r['field_count'],90);self.assertEqual(r['ledger_count'],7);self.assertEqual(r['received_pair_count'],0);self.assertEqual(len(r['adjudication_queue']),90);self.assertFalse(r['clinical_signoff'])
    def test_historical_concordance_keeps_later_hold(self):
        with tempfile.TemporaryDirectory() as d:
            r=assemble({LEDGERS[0]:self.pair(d,LEDGERS[0])});f=next(x for x in r['fields'] if x['id']=='r-hr');self.assertEqual(f['status'],'later_source_hold');self.assertIn('s28-version',f['later_open_source_questions']);self.assertIn('r-hr',r['adjudication_queue']);self.assertIn('r-time',r['adjudication_queue']);self.assertFalse(r['clinical_signoff'])
    def test_all_agree_still_hold(self):
        with tempfile.TemporaryDirectory() as d:
            r=assemble({n:self.pair(d,n) for n in LEDGERS});self.assertEqual(r['received_pair_count'],7);self.assertIn('s29-motor',r['adjudication_queue']);self.assertIn('r-hr',r['adjudication_queue']);self.assertTrue(r['scientific_hold'])
    def test_mismatched_reviewers(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):assemble({LEDGERS[0]:self.pair(d,LEDGERS[0]),LEDGERS[1]:self.pair(d,LEDGERS[1],('Synthetic C','Synthetic D'))})
    def test_stale_export(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):assemble({LEDGERS[1]:self.pair(d,LEDGERS[0])})
    def test_tampered_ledger(self):
        with tempfile.TemporaryDirectory() as d:
            for n in (*LEDGERS,'review_manifest_v29.json'):shutil.copyfile(P/n,Path(d)/n)
            (Path(d)/LEDGERS[0]).write_bytes((P/LEDGERS[0]).read_bytes()+b'\n')
            with self.assertRaises(ValueError):assemble({},Path(d))
    def test_unknown_ledger(self):
        with self.assertRaises(ValueError):assemble({'unlisted.json':['a','b']})
