from copy import deepcopy
from source_version_gate_v33 import classify

def fixture():
    return {'original':{'version_id':'old','locator':'Table 2'}, 'current':{'version_id':'new','locator':'Table 2','version_date':'2026-12-16','sha256':'a'*64,'access':'direct_authoritative'},'checks':{k:'checked' for k in ('publisher_notices','corrected_figure_or_table','supplements','registry_history')},'comparison':'corrected'}

def test_corrected_is_historical_candidate():
    assert classify(fixture())=='resolved_historical_candidate'

def test_persistent_candidate_not_approval():
    r=fixture();r['comparison']='persists';assert classify(r)=='current_discrepancy_candidate'

def test_mirror_never_authoritative():
    r=fixture();r['current']['access']='mirror';assert classify(r)=='hold_current_version_unverified'

def test_missing_history_holds():
    r=fixture();r['checks']['registry_history']='blocked';assert classify(r)=='hold_version_check_incomplete'

def test_identical_provenance_holds():
    r=fixture();r['current']['version_id']='old';assert classify(r)=='hold_missing_distinct_provenance'

def test_unknown_comparison_holds():
    r=fixture();r['comparison']='unknown';assert classify(r)=='hold_comparison_unresolved'

def test_missing_hash_holds():
    r=fixture();del r['current']['sha256'];assert classify(r)=='hold_current_version_unverified'
