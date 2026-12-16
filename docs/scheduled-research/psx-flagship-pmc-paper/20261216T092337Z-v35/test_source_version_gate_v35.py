from hashlib import sha256
from copy import deepcopy
import pytest
from source_version_gate_v35 import classify
from test_source_version_gate_v33 import fixture

OLD, NEW = b'synthetic old source', b'synthetic new source'

def record():
    r = fixture()
    r['original'].update(version_date='2025-01-01', sha256=sha256(OLD).hexdigest())
    r['current']['sha256'] = sha256(NEW).hexdigest()
    r['check_evidence'] = {k: {'locator': 'synthetic fixture', 'rationale': 'test only'} for k in r['checks']}
    return r

def test_verified_candidate_only():
    assert classify(record(), OLD, NEW) == 'resolved_historical_candidate'

def test_no_bytes():
    assert classify(record()) == 'hold_source_bytes_unverified'

def test_mismatched_bytes():
    assert classify(record(), OLD, OLD) == 'hold_source_bytes_unverified'

def test_invalid_hash():
    r=record(); r['current']['sha256']='fake'
    assert classify(r, OLD, NEW) == 'hold_source_bytes_unverified'

def test_identical_bytes_correction():
    r=record(); r['current']['sha256']=sha256(OLD).hexdigest()
    assert classify(r, OLD, OLD) == 'hold_identical_bytes_claimed_correction'

def test_version_order():
    r=record(); r['current']['version_date']='2024-01-01'
    assert classify(r, OLD, NEW) == 'hold_version_order'

def test_missing_check_evidence():
    r=record(); del r['check_evidence']['registry_history']
    assert classify(r, OLD, NEW) == 'hold_check_evidence_missing'

def test_partial_date():
    r=record(); r['original']['version_date']='2025'
    assert classify(r, OLD, NEW) == 'hold_version_date_unverified'

def test_real_records_hold():
    import json
    from pathlib import Path
    for r in json.loads(Path(__file__).with_name('source_version_records_v33.json').read_text()):
        assert classify(r).startswith('hold_')
