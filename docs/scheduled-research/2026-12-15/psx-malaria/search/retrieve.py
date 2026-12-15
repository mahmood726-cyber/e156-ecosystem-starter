#!/usr/bin/env python3
"""PSX-MAL-01 protocol v1.0 native discovery; Python 3.9+, stdlib only."""
import argparse
import datetime as dt
import hashlib
import json
import pathlib
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

PM = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
CT = 'https://clinicaltrials.gov/api/v2/studies'
PUBMED = {
    'pm_main': '( "Malaria, Vivax"[Mesh] OR "Plasmodium vivax"[Mesh] OR vivax[tiab] OR "P vivax"[tiab] OR "P. vivax"[tiab] ) AND ( tafenoquine[nm] OR tafenoquine[tiab] OR krintafel[tiab] OR kozenis[tiab] OR "WR 238605"[tiab] OR WR238605[tiab] OR "SB 252263"[tiab] OR SB252263[tiab] )',
    'pm_gap': '(tafenoquine[tiab] OR tafenoquine[nm] OR krintafel[tiab] OR kozenis[tiab] OR WR238605[tiab] OR "WR 238605"[tiab])',
}
CTGOV = {
    'ct_main': {'query.cond': 'Malaria', 'query.intr': 'Tafenoquine'},
    'ct_gap': {'query.term': 'tafenoquine OR Krintafel OR Kozenis OR WR238605 OR "WR 238605"'},
}


def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def unique_count(ids, expected):
    if len(ids) != expected or len(set(ids)) != expected:
        raise ValueError(f'Count mismatch: expected {expected}, rows {len(ids)}, unique {len(set(ids))}')


def pm_search(get, label, term, page_size=500):
    ids, expected = [], None
    while expected is None or len(ids) < expected:
        page = get(PM + 'esearch.fcgi', {'db': 'pubmed', 'term': term, 'retmode': 'json', 'retmax': page_size, 'retstart': len(ids), 'sort': 'pub date'}, f'{label}-{len(ids):06d}.json')
        result = json.loads(page)['esearchresult']
        if result.get('errorlist') or result.get('ERROR'):
            raise ValueError(f'ESearch reported error: {result}')
        count = int(result['count'])
        if expected is None:
            expected = count
        if count != expected or expected > 9999:
            raise ValueError('PubMed count changed or exceeds ESearch retrieval limit; amend and rerun')
        batch = result['idlist']
        if any(not isinstance(x, str) or not x.isdigit() for x in batch):
            raise ValueError('Invalid PMID')
        if not batch and len(ids) < expected:
            raise ValueError('Unexpected empty PubMed page')
        ids.extend(batch)
        if len(ids) > expected or len(set(ids)) != len(ids):
            raise ValueError('PubMed page overlap or count overflow')
    unique_count(ids, expected)
    return ids


def pm_fetch(get, ids, batch_size=100):
    observed = []
    for i in range(0, len(ids), batch_size):
        batch = ids[i:i + batch_size]
        xml = get(PM + 'efetch.fcgi', {'db': 'pubmed', 'id': ','.join(batch), 'retmode': 'xml'}, f'pm_records-{i:06d}.xml')
        root = ET.fromstring(xml)
        if root.tag != 'PubmedArticleSet':
            raise ValueError('Unexpected EFetch XML root')
        found = [x.text for x in root.findall('./PubmedArticle/MedlineCitation/PMID') + root.findall('./PubmedBookArticle/BookDocument/PMID')]
        unique_count(found, len(batch))
        if set(found) != set(batch):
            raise ValueError('EFetch record identity mismatch')
        observed.extend(found)
    return observed


def ct_search(get, label, query, page_size=100):
    ids, expected, token, seen = [], None, None, set()
    page_no = 0
    while True:
        params = dict(query, pageSize=page_size, countTotal='true', format='json')
        if token:
            params['pageToken'] = token
        page = json.loads(get(CT, params, f'{label}-{page_no:04d}.json'))
        total = int(page['totalCount'])
        if expected is None:
            expected = total
        if total != expected:
            raise ValueError('ClinicalTrials.gov count changed during pagination')
        for study in page['studies']:
            nct = study['protocolSection']['identificationModule']['nctId']
            if not isinstance(nct, str) or len(nct) != 11 or not nct.startswith('NCT') or not nct[3:].isdigit():
                raise ValueError('Invalid NCT identifier')
            ids.append(nct)
        if len(ids) > expected or len(set(ids)) != len(ids):
            raise ValueError('ClinicalTrials.gov duplicate record or count overflow')
        token = page.get('nextPageToken')
        if not token:
            break
        if token in seen or not page['studies']:
            raise ValueError('ClinicalTrials.gov repeated token or empty intermediate page')
        seen.add(token)
        page_no += 1
    unique_count(ids, expected)
    return ids


def run(out, email):
    out.mkdir(parents=True, exist_ok=False)
    started, logs, membership = utc(), [], {}
    failures = {}

    def get(base, params, name):
        actual = dict(params)
        if base.startswith(PM):
            actual.update(tool='psx_mal01', email=email)
        url = base + '?' + urllib.parse.urlencode(actual)
        for attempt in range(1, 4):
            # Contact email is supplied to NCBI, not stored in the project log.
            entry = {'utc': utc(), 'endpoint': base, 'params': params, 'file': name, 'attempt': attempt}
            try:
                time.sleep(0.4 if base.startswith(PM) else 0.2)
                req = urllib.request.Request(url, headers={'User-Agent': 'PSX-MAL-01 research retrieval/1.0'})
                with urllib.request.urlopen(req, timeout=45) as resp:
                    raw = resp.read()
                    entry['http_status'] = resp.status
                (out / name).write_bytes(raw)
                entry.update(bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
                return raw
            except Exception as e:
                entry['error'] = f'{type(e).__name__}: {e}'
                if attempt == 3:
                    raise
                time.sleep(attempt * 2)
            finally:
                logs.append(entry)
                dump(out / 'requests.json', logs)

    for label, term in PUBMED.items():
        try:
            membership[label] = pm_search(get, label, term)
        except Exception as e:
            failures[label] = str(e)
    for label, query in CTGOV.items():
        try:
            membership[label] = ct_search(get, label, query)
        except Exception as e:
            failures[label] = str(e)
    pm_ids = sorted({i for k, v in membership.items() if k.startswith('pm_') for i in v}, key=int)
    try:
        pm_fetch(get, pm_ids)
    except Exception as e:
        failures['pm_records'] = str(e)
    dump(out / 'membership.json', membership)
    dump(out / 'manifest.json', {'protocol': 'v1.0', 'protocol_commit': 'fd2a75413090c1fc84503e6073864f13b6356fe5', 'started_utc': started, 'finished_utc': utc(), 'native_retrieval_complete': not failures, 'failures': failures, 'stream_counts': {k: len(v) for k, v in membership.items()}, 'scope': 'Native sources only; citation and other database checks separate. No screening or cross-source deduplication.'})
    return 1 if failures else 0


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', required=True, type=pathlib.Path, help='New directory; existing run is never overwritten')
    p.add_argument('--email', required=True, help='Your own NCBI contact email')
    args = p.parse_args()
    raise SystemExit(run(args.out, args.email))
