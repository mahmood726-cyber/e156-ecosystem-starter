"""Recover candidate report IDs from verified native-search-v0.1 receipts.
Not source authentication, search completeness, eligibility or human approval.
"""
import hashlib, json, pathlib, re, sys, unittest, tempfile
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit, parse_qs


def recover(root):
    root = pathlib.Path(root)
    rows, issues, receipts = [], [], []
    tags, files = set(), set()
    def fail(line, msg):
        issues.append({'line': line, 'issue': str(msg)})
    for line, rawlog in enumerate((root / 'requests.jsonl').read_text().splitlines(), 1):
        try:
            r = json.loads(rawlog)
            tag = r['tag']
            if tag in tags:
                raise ValueError('duplicate tag')
            tags.add(tag)
            if r.get('http_status') != 200 or r.get('error'):
                raise ValueError('request not successful')
            name = r['file']
            if name != tag + '.raw' or pathlib.Path(name).name != name or name in files:
                raise ValueError('invalid or duplicate filename')
            files.add(name)
            p = root / name
            if p.is_symlink():
                raise ValueError('symlink not allowed')
            u = urlsplit(r['url']); q = parse_qs(u.query)
            pm = re.fullmatch(r'(P[12])-efetch-(\d+)', tag)
            ct = re.fullmatch(r'(C[12])-(\d+)', tag)
            es = re.fullmatch(r'P[12]-esearch', tag)
            if not (pm or ct or es):
                raise ValueError('unsupported receipt tag')
            expected = ('clinicaltrials.gov', '/api/v2/studies') if ct else ('eutils.ncbi.nlm.nih.gov', '/entrez/eutils/' + ('esearch.fcgi' if es else 'efetch.fcgi'))
            if u.scheme != 'https' or (u.netloc, u.path) != expected:
                raise ValueError('unexpected endpoint')
            if pm and (q.get('db') != ['pubmed'] or q.get('retstart') != [pm[2]]):
                raise ValueError('EFetch offset/database mismatch')
            data = p.read_bytes(); digest = hashlib.sha256(data).hexdigest()
            if digest != r['sha256'] or len(data) != r['bytes']:
                raise ValueError('receipt hash or byte count mismatch')
            receipt = {'line': line, 'tag': tag, 'file': name, 'sha256': digest, 'url': r['url']}
            receipts.append(receipt)
            def add(kind, ident, locator, links=None):
                pattern = r'[1-9][0-9]*' if kind == 'PMID' else r'NCT[0-9]{8}'
                if not isinstance(ident, str) or not re.fullmatch(pattern, ident):
                    fail(line, 'invalid identifier at ' + locator); return
                rows.append({'kind': kind, 'id': ident, 'locator': locator, 'receipt': receipt, 'candidate_links': links or []})
            if ct:
                obj = json.loads(data)
                for i, study in enumerate(obj['studies']):
                    ptr = f'/studies/{i}/protocolSection/identificationModule/nctId'
                    try:
                        add('NCT', study['protocolSection']['identificationModule']['nctId'], ptr)
                    except (KeyError, TypeError):
                        fail(line, 'missing identifier at ' + ptr)
            elif pm:
                # No DTD/entity expansion needed for bibliographic identity recovery.
                if b'<!ENTITY' in data.upper():
                    raise ValueError('entity declaration not accepted')
                doc = ET.fromstring(data)
                if doc.tag != 'PubmedArticleSet' or doc.find('.//ERROR') is not None:
                    raise ValueError('invalid EFetch document')
                indexes = {}
                for report in doc:
                    k = report.tag; indexes[k] = indexes.get(k, 0) + 1
                    path = {'PubmedArticle': 'MedlineCitation/PMID', 'PubmedBookArticle': 'BookDocument/PMID'}.get(k)
                    if not path:
                        fail(line, 'unsupported report ' + k); continue
                    prefix = f'/PubmedArticleSet/{k}[{indexes[k]}]'
                    links = []
                    for parent in ['PubmedData/ArticleIdList', 'PubmedBookData/ArticleIdList']:
                        for j, node in enumerate(report.findall(parent + '/ArticleId'), 1):
                            if node.get('IdType') == 'doi' and node.text:
                                links.append({'kind': 'DOI', 'value': node.text, 'locator': f'{prefix}/{parent}/ArticleId[{j}]'})
                    for j, node in enumerate(report.findall('MedlineCitation/Article/DataBankList/DataBank/AccessionNumberList/AccessionNumber'), 1):
                        if re.fullmatch(r'NCT[0-9]{8}', node.text or ''):
                            links.append({'kind': 'NCT', 'value': node.text, 'locator': f'({prefix}/MedlineCitation/Article/DataBankList/DataBank/AccessionNumberList/AccessionNumber)[{j}]'})
                    add('PMID', report.findtext(path), prefix + '/' + path, links)
            else:
                # ESearch history receipts retained, not treated as report records.
                json.loads(data)['esearchresult']
        except (ValueError, KeyError, TypeError, OSError, ET.ParseError, AttributeError) as exc:
            fail(line, exc)
    return {'occurrences': rows, 'verified_byte_receipts': receipts, 'issues': issues, 'search_complete': False, 'final_gate': False}


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = pathlib.Path(self.tmp.name); (self.root / 'requests.jsonl').touch()
    def put(self, tag, data, url, **overrides):
        name = tag + '.raw'; (self.root / name).write_bytes(data)
        r = dict(tag=tag, file=name, url=url, http_status=200, sha256=hashlib.sha256(data).hexdigest(), bytes=len(data)); r.update(overrides)
        with (self.root / 'requests.jsonl').open('a') as f: f.write(json.dumps(r) + '\n')
    def ct(self, **kw):
        self.put('C1-0', b'{"studies":[{"protocolSection":{"identificationModule":{"nctId":"NCT00000001"}}},{}, {"protocolSection":{"identificationModule":{"nctId":"NCT00000002"}}}]}', 'https://clinicaltrials.gov/api/v2/studies', **kw)
    def test_partial(self):
        self.ct(); r = recover(self.root); self.assertEqual(len(r['occurrences']), 2); self.assertEqual(len(r['issues']), 1); self.assertFalse(r['final_gate']); self.assertIn('/2/', r['occurrences'][1]['locator'])
    def test_hash(self):
        self.ct(sha256='0'*64); self.assertEqual(recover(self.root)['occurrences'], [])
    def test_bytes(self):
        self.ct(bytes=0); self.assertEqual(recover(self.root)['occurrences'], [])
    def test_failed(self):
        self.ct(http_status=503); self.assertEqual(recover(self.root)['occurrences'], [])
    def test_path(self):
        self.ct(file='../C1-0.raw'); self.assertEqual(recover(self.root)['occurrences'], [])
    def test_duplicate(self):
        self.ct(); self.ct(); self.assertEqual(len(recover(self.root)['occurrences']), 2)
    def test_xml(self):
        self.put('P1-efetch-0', b'<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>123</PMID></MedlineCitation><PubmedData><ArticleIdList><ArticleId IdType="doi">10.1/example</ArticleId></ArticleIdList></PubmedData></PubmedArticle><PubmedBookArticle><BookDocument><PMID>456</PMID></BookDocument></PubmedBookArticle></PubmedArticleSet>', 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retstart=0'); r = recover(self.root); self.assertEqual([x['id'] for x in r['occurrences']], ['123','456']); self.assertEqual(r['occurrences'][0]['candidate_links'][0]['value'], '10.1/example')
    def test_empty(self):
        self.assertFalse(recover(self.root)['search_complete'])
    def test_wrong_endpoint(self):
        self.put('C1-0', b'{}', 'https://example.org/api/v2/studies'); self.assertEqual(len(recover(self.root)['issues']), 1)


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps(recover(sys.argv[1]), indent=2))
