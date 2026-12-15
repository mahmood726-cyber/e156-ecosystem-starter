"""Supplemental AACT flat-file recovery, not native CT.gov evidence or screening."""
import argparse, csv, hashlib, json, re, tempfile, unittest
from pathlib import Path

TABLES = ('studies', 'design_groups', 'design_group_interventions', 'interventions',
          'participant_flows', 'milestones', 'drop_withdrawals', 'result_groups',
          'baseline_counts', 'baseline_measurements', 'outcomes', 'outcome_counts',
          'outcome_measurements', 'outcome_analyses', 'outcome_analysis_groups',
          'reported_events', 'reported_event_totals', 'study_references')

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def recover(root, nct, snapshot):
    if not re.fullmatch(r'NCT[0-9]{8}', nct) or not snapshot.strip():
        raise ValueError('exact NCT ID and documented snapshot identifier required')
    result = {'nct_id': nct, 'snapshot_claim': snapshot, 'snapshot_authenticated': False,
              'source': 'AACT derived flat files; not native CT.gov JSON',
              'tables': {}, 'issues': [], 'formal_search_complete': False,
              'human_confirmed': False, 'final_gate': False}
    for table in TABLES:
        path = root / (table + '.txt')
        rec = {'file': path.name, 'sha256': None, 'rows': [], 'status': 'missing'}
        result['tables'][table] = rec
        if not path.is_file() or path.is_symlink():
            result['issues'].append(table + ': missing or symlink')
            continue
        try:
            rec['sha256'] = sha(path)
            with path.open(encoding='utf-8-sig', newline='') as f:
                reader = csv.reader(f, delimiter='|', strict=True)
                header = next(reader)
                if len(set(header)) != len(header) or 'nct_id' not in header:
                    raise ValueError('invalid header')
                ix = header.index('nct_id')
                while True:
                    start = reader.line_num + 1
                    try:
                        row = next(reader)
                    except StopIteration:
                        break
                    if len(row) != len(header):
                        raise ValueError('ragged row at line ' + str(start))
                    if row[ix] == nct:
                        values = dict(zip(header, row))
                        rec['rows'].append({'line_start': start, 'line_end': reader.line_num,
                                            'values': values})
            if sha(path) != rec['sha256']:
                raise ValueError('file changed during scan')
            rec['status'] = 'scanned'
        except (OSError, UnicodeError, csv.Error, ValueError, StopIteration) as e:
            rec['status'] = 'invalid_or_partial'
            result['issues'].append(table + ': ' + str(e))
    # Preserve independent tables and original values: no join on group-code alone.
    # AACT row IDs are snapshot-local; empty string is not zero, and no CT.gov pointer is inferred.
    studies = result['tables']['studies']
    if studies['status'] != 'scanned' or len(studies['rows']) != 1:
        result['issues'].append('study identity not uniquely recovered')
    result['all_listed_files_scanned'] = all(t['status'] == 'scanned' for t in result['tables'].values())
    return result

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
    def tearDown(self):
        self.tmp.cleanup()
    def put(self, table, data):
        (self.root / (table + '.txt')).write_text(data, encoding='utf-8')
    def run_it(self):
        return recover(self.root, 'NCT01959425', 'synthetic fixture')
    def test_exact_and_blank(self):
        self.put('studies', 'nct_id|enrollment\nNCT01959425|80\nNCT01959426|7\n')
        self.put('outcome_measurements', 'nct_id|param_value|ctgov_group_code\nNCT01959425||OG000\nNCT01959425|0|OG001\n')
        r = self.run_it()
        self.assertEqual(len(r['tables']['studies']['rows']), 1)
        self.assertEqual([x['values']['param_value'] for x in r['tables']['outcome_measurements']['rows']], ['', '0'])
    def test_multiline_and_hash(self):
        self.put('outcomes', 'nct_id|description\nNCT01959425|"a\nb"\n')
        t = self.run_it()['tables']['outcomes']
        self.assertEqual((t['rows'][0]['line_start'], t['rows'][0]['line_end']), (2, 3))
        self.assertEqual(t['sha256'], sha(self.root / 'outcomes.txt'))
    def test_partial(self):
        self.put('studies', 'nct_id|id\nNCT01959425|1\nbad\n')
        t = self.run_it()['tables']['studies']
        self.assertEqual(t['status'], 'invalid_or_partial')
        self.assertEqual(len(t['rows']), 1)
    def test_duplicate_header(self):
        self.put('studies', 'nct_id|nct_id\nNCT01959425|NCT01959425\n')
        self.assertEqual(self.run_it()['tables']['studies']['status'], 'invalid_or_partial')
    def test_missing_and_gates(self):
        r = self.run_it()
        self.assertFalse(r['all_listed_files_scanned'] or r['final_gate'] or r['formal_search_complete'])
    def test_no_merge(self):
        self.put('result_groups', 'nct_id|id|ctgov_group_code|title\nNCT01959425|1|OG000|a\nNCT01959425|2|OG000|b\n')
        self.assertEqual(len(self.run_it()['tables']['result_groups']['rows']), 2)
    def test_id_validation(self):
        with self.assertRaises(ValueError):
            recover(self.root, 'NCT01959425 OR 1=1', 'fixture')

if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['--test']:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        p = argparse.ArgumentParser(description=__doc__)
        p.add_argument('directory', type=Path)
        p.add_argument('snapshot')
        p.add_argument('--nct', default='NCT01959425')
        args = p.parse_args()
        print(json.dumps(recover(args.directory, args.nct, args.snapshot), indent=2))
