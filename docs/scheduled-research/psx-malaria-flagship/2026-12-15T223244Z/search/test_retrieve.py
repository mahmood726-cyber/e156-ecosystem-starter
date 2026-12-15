import json
import unittest
from retrieve import pm_search, pm_fetch, ct_search


def pm_page(count, ids):
    return json.dumps({'esearchresult': {'count': str(count), 'idlist': ids}}).encode()


def ct_page(count, ids, token=None):
    d = {'totalCount': count, 'studies': [{'protocolSection': {'identificationModule': {'nctId': i}}} for i in ids]}
    if token is not None:
        d['nextPageToken'] = token
    return json.dumps(d).encode()


def mock(*pages):
    it = iter(pages)
    return lambda *a: next(it)


class Retrieval(unittest.TestCase):
    def test_pubmed_paging(self):
        self.assertEqual(pm_search(mock(pm_page(3, ['1','2']), pm_page(3, ['3'])), 'test', 'x', 2), ['1','2','3'])
    def test_pubmed_zero(self):
        self.assertEqual(pm_search(mock(pm_page(0, [])), 'test', 'x'), [])
    def test_pubmed_duplicate(self):
        with self.assertRaises(ValueError):
            pm_search(mock(pm_page(2, ['1']), pm_page(2, ['1'])), 'test', 'x', 1)
    def test_pubmed_empty_page(self):
        with self.assertRaises(ValueError):
            pm_search(mock(pm_page(2, ['1']), pm_page(2, [])), 'test', 'x', 1)
    def test_pubmed_count_drift(self):
        with self.assertRaises(ValueError):
            pm_search(mock(pm_page(2, ['1']), pm_page(3, ['2'])), 'test', 'x', 1)
    def test_pubmed_limit(self):
        with self.assertRaises(ValueError):
            pm_search(mock(pm_page(10000, ['1'])), 'test', 'x')
    def test_efetch_identity(self):
        xml = b'<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>1</PMID></MedlineCitation></PubmedArticle></PubmedArticleSet>'
        self.assertEqual(pm_fetch(mock(xml), ['1']), ['1'])
        with self.assertRaises(ValueError):
            pm_fetch(mock(xml), ['2'])
    def test_ct_paging(self):
        self.assertEqual(ct_search(mock(ct_page(2, ['NCT00000001'], 'a'), ct_page(2, ['NCT00000002'])), 'test', {}), ['NCT00000001','NCT00000002'])
    def test_ct_repeat_token(self):
        with self.assertRaises(ValueError):
            ct_search(mock(ct_page(3, ['NCT00000001'], 'a'), ct_page(3, ['NCT00000002'], 'a')), 'test', {})
    def test_ct_truncation(self):
        with self.assertRaises(ValueError):
            ct_search(mock(ct_page(2, ['NCT00000001'])), 'test', {})
    def test_ct_duplicate(self):
        with self.assertRaises(ValueError):
            ct_search(mock(ct_page(2, ['NCT00000001'], 'a'), ct_page(2, ['NCT00000001'])), 'test', {})


if __name__ == '__main__':
    unittest.main()
