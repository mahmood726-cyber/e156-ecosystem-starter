import csv, unittest
from pathlib import Path
from mr_direction_v32 import summarize
P=Path(__file__).resolve().parent
class DirectionTest(unittest.TestCase):
    def setUp(self):
        with (P/'mr_direction_v32.csv').open() as f:
            self.rows=list(csv.DictReader(f))
    def test_observed_complement(self):
        a,b=map(summarize,self.rows)
        self.assertEqual((a['teer']['gt2'],a['control']['gt2']),(11,93))
        self.assertEqual((b['teer']['gt2'],b['control']['gt2']),(14,76))
    def test_direction(self):
        for r in self.rows:
            a=summarize(r)
            self.assertGreater(a['rr_le2_observed'],1)
            self.assertLess(a['rr_gt2_observed'],1)
            self.assertFalse(a['ge2_identifiable'])
            self.assertFalse(a['human_verified'])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            summarize(dict(self.rows[0],le2_teer='211'))
    def test_unassessed(self):
        a,b=map(summarize,self.rows)
        self.assertEqual((a['teer']['not_assessed'],a['control']['not_assessed']),(92,137))
        self.assertEqual((b['teer']['not_assessed'],b['control']['not_assessed']),(104,136))
