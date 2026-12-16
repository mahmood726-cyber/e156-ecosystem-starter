import json, hashlib, re
from pathlib import Path
from lxml import etree
P=Path(__file__).parent
A=json.loads((P/'evidence_addendum_v34.json').read_text())

def test_separate_provenance_and_correction():
    old, notice, corrected=A['source_versions']
    assert len({r['id'] for r in A['source_versions']})==3
    assert old['mean_difference_m']!=corrected['mean_difference_m']
    assert old['ci95_m'][0]>0>corrected['ci95_m'][0]
    assert old['p']<.05<corrected['p']
    assert all(notice[k]==corrected[k] for k in ('mean_difference_m','ci95_m','p'))
    assert all(r['sha256'] is None for r in A['source_versions'])
    assert 'strict source-byte gate remains open' in A['correction_classification']

def test_secondary_report_not_new_trial():
    r=A['report_family']
    assert r['report_id']=='PMID42120116' and len(set(r['trial_family_ids']))==2
    assert not r['independent_randomized_cohort'] and not r['primary_pool_eligible'] and not r['human_verified']

def test_manuscript_only_additive():
    old=(P/'manuscript_draft_v32.md').read_text()
    new=(P/'manuscript_draft_v34.md').read_text()
    addition='\n\n'.join(A['paragraphs'])+'\n\n'
    suffix=''.join(f'{i}. {r}\n' for i,r in enumerate(A['references'],35))
    assert new.endswith(suffix) and new[:-len(suffix)].replace(addition,'',1)==old

def test_previous_manifest_immutable():
    for line in (P/'SHA256SUMS-v33.txt').read_text().splitlines():
        digest, path=line.split('  ',1)
        assert hashlib.sha256((P/path).read_bytes()).hexdigest()==digest,path

def test_staging_not_release():
    g=json.loads((P/'publication_gate_v34.json').read_text())
    assert g['dtd_valid'] and g['reference_count']==g['references_cited']==37
    assert not g['deposit_ready'] and not g['human_signoff']
    assert g['manuscript_sha256']==hashlib.sha256((P/'manuscript_draft_v34.md').read_bytes()).hexdigest()
    assert g['xml_sha256']==hashlib.sha256((P/'manuscript_STAGING_NOT_FOR_DEPOSIT_v34.xml').read_bytes()).hexdigest()
    xml=etree.parse(str(P/'manuscript_STAGING_NOT_FOR_DEPOSIT_v34.xml'))
    assert len(xml.xpath('//ref'))==37
