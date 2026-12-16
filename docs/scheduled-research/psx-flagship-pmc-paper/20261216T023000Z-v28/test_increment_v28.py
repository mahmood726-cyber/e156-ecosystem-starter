import csv, copy, io, json, hashlib, unittest
from pathlib import Path
from apply_overlay_v28 import apply_overlay, ALLOWED
P=Path(__file__).parent
class V28(unittest.TestCase):
    def setUp(self):
        self.raw=(P/'candidate_v05.csv').read_bytes()
        self.overlay=json.loads((P/'provenance_overlay_v28.json').read_text())
    def test_exact_numeric_and_other_fields(self):
        old=list(csv.DictReader(io.StringIO(self.raw.decode())))
        new=list(csv.DictReader(io.StringIO(apply_overlay(self.raw,self.overlay))))
        self.assertEqual(len(old),len(new))
        for a,b in zip(old,new):
            self.assertEqual({k:v for k,v in a.items() if k not in ALLOWED},{k:v for k,v in b.items() if k not in ALLOWED})
        self.assertEqual(old[:2],new[:2]);self.assertIn('November 14',new[2]['source_status'])
        self.assertEqual(new[2]['human_verified'],'false')
    def test_bad_hash(self):
        with self.assertRaises(ValueError):apply_overlay(self.raw+b'\n',self.overlay)
    def test_numeric_override(self):
        self.overlay['changes'][0]['fields']['hr']='0.50'
        with self.assertRaises(ValueError):apply_overlay(self.raw,self.overlay)
    def test_signoff_override(self):
        self.overlay['changes'][0]['human_verified']=True
        with self.assertRaises(ValueError):apply_overlay(self.raw,self.overlay)
    def test_duplicate_target(self):
        self.overlay['changes']*=2
        with self.assertRaises(ValueError):apply_overlay(self.raw,self.overlay)
    def test_registry_disposition(self):
        with (P/'registry_gap_v28.csv').open() as f: r=list(csv.DictReader(f))
        self.assertEqual(len({x['record_id'] for x in r}),3)
        self.assertTrue(all(x['human_status']=='pending' for x in r))
        self.assertIn('nonrandomized',r[0]['decision']);self.assertIn('awaiting',r[1]['decision']);self.assertIn('existing',r[2]['decision'])
