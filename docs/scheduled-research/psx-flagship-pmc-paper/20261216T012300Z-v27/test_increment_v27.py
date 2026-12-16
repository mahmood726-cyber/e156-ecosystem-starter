import csv, hashlib, json, unittest
from pathlib import Path
from reconcile import reconcile
from build_jats_v27 import validate
P=Path(__file__).parent
class V27(unittest.TestCase):
 def test_arm_labels(self):
  with (P/'arm_identity_v27.csv').open() as f: rows=list(csv.DictReader(f))
  self.assertEqual(len(rows),10)
  self.assertEqual(sum(r['reported_n']!=r['benchmark_n'] for r in rows),6)
  self.assertTrue(all(r['human_verified']=='false' for r in rows))
 def test_review_open(self):
  raw=(P/'supplement_ledger_v27.json').read_bytes();fs=json.loads(raw)
  def mock(n):return {'project':'PSX-MTEER-01','schema':'psx-review-v0.16','ledger_sha256':hashlib.sha256(raw).hexdigest(),'reviewer':n,'decisions':[dict(id=f['id'],field_sha256=f['field_sha256'],decision='agree',note='',time_utc='2026-12-16T01:30:00Z') for f in fs]}
  r=reconcile(mock('Synthetic A'),mock('Synthetic B'),raw);self.assertEqual(len(r['adjudication_queue']),2);self.assertFalse(r['clinical_signoff'])
 def test_original_unchanged(self):
  old={l.split(maxsplit=1)[1].removeprefix('./'):l.split()[0] for l in (P/'SHA256SUMS-v26.txt').read_text().splitlines()}
  for n in ['candidate_v05.csv','evidence_ledger.json','supplement_ledger_v26.json','protocol.bundle','allmeta_core_receipt_v20.json']:
   self.assertEqual(hashlib.sha256((P/n).read_bytes()).hexdigest(),old[n])
 def test_jats(self):
  r=validate();self.assertTrue(r['dtd_valid']);self.assertFalse(r['deposit_ready'])
