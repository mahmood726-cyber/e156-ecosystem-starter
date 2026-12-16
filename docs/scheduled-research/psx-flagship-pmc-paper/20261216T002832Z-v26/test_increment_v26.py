import csv, hashlib, json, unittest
from pathlib import Path
from reconcile import reconcile
from build_jats_v26 import validate
P=Path(__file__).parent
class V26(unittest.TestCase):
 def test_risk_table(self):
  with (P/'mitra_fr_risk_sets_v26.csv').open() as f: rows=list(csv.DictReader(f))
  self.assertEqual(len(rows),72)
  def counts(endpoint,arm):return [int(r['displayed_at_risk']) for r in rows if r['endpoint']==endpoint and r['arm']==arm]
  for arm in ['TEER','control']:
   self.assertEqual(counts('composite',arm),counts('first_HF_hospitalization',arm));self.assertEqual(counts('all_cause_death',arm),counts('recurrent_HF_hospitalization',arm))
  self.assertEqual(counts('all_cause_death','TEER')[::8],[151,63]);self.assertEqual(counts('all_cause_death','control')[::8],[152,56]);self.assertTrue(all(r['human_verified']=='false' for r in rows))
 def test_human_contract(self):
  raw=(P/'supplement_ledger_v26.json').read_bytes();fields=json.loads(raw)
  def mock(n):return {'project':'PSX-MTEER-01','schema':'psx-review-v0.16','ledger_sha256':hashlib.sha256(raw).hexdigest(),'reviewer':n,'decisions':[dict(id=f['id'],field_sha256=f['field_sha256'],decision='agree',note='',time_utc='2026-12-16T00:30:00Z') for f in fields]}
  r=reconcile(mock('Synthetic A'),mock('Synthetic B'),raw);self.assertEqual(len(r['adjudication_queue']),3);self.assertFalse(r['clinical_signoff'])
 def test_previous_science_unchanged(self):
  manifest={l.split(maxsplit=1)[1].removeprefix('./'):l.split()[0] for l in (P/'SHA256SUMS-v25.txt').read_text().splitlines()}
  for n in ['candidate_v05.csv','evidence_ledger.json','supplement_ledger_v23.json','supplement_ledger_v25.json','protocol.bundle','allmeta_core_receipt_v20.json']:
   self.assertEqual(hashlib.sha256((P/n).read_bytes()).hexdigest(),manifest[n])
 def test_jats(self):
  r=validate();self.assertTrue(r['dtd_valid']);self.assertEqual(r['references_cited'],29);self.assertFalse(r['deposit_ready'])
