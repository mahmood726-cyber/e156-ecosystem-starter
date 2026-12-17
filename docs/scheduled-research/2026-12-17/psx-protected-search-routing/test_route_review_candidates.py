import copy,json,unittest
from pathlib import Path
from route_review_candidates import prepare,LANES,ID
fixtures=Path(__file__).resolve().with_name('base-routes.json')
class NavigationTests(unittest.TestCase):
 def setUp(self):self.b=json.loads(fixtures.read_text())
 def test_exact_route_preservation(self):
  out,s=prepare(self.b)
  self.assertEqual(sum(x['unique_pmids'] for x in s.values()),8917)
  self.assertEqual(sum(x['unique_ncts'] for x in s.values()),713)
  for lane in LANES:
   published=self.b['lanes'][lane]['sets']
   for route,ids in published.items():
    self.assertEqual(set(ids),{x['id'] for x in out[lane] if route in x['retrieval_routes']})
 def test_review_scoped_keys(self):
  b=copy.deepcopy(self.b)
  same=b['lanes']['af']['sets']['pubmed_priority'][0]
  b['lanes']['mteer']['sets']['pubmed_priority'].append(same)
  out,_=prepare(b)
  self.assertTrue(any(x['id']==same and x['review']=='af' for x in out['af']))
  self.assertTrue(any(x['id']==same and x['review']=='mteer' for x in out['mteer']))
 def test_not_a_human_decision_or_exclusion(self):
  out,_=prepare(self.b)
  self.assertTrue(all(x['human_a'] is x['human_b'] is x['adjudication'] is None for lane in out.values() for x in lane))
  self.b['lanes']['af']['groups'][0]['decision_a']='include'
  with self.assertRaises(ValueError):prepare(self.b)
 def test_two_families_not_silently_merged(self):
  out,_=prepare(self.b)
  for x in self.b['linked_multi_trial_reports']:
   record=next((p for p in out[x['lane']] if p['id']==x['pmid']),None)
   if record:
    self.assertTrue(record['multi_trial_report'])
    self.assertTrue(set(x['parents']).issubset(record['candidate_families']))
if __name__=='__main__':unittest.main()
