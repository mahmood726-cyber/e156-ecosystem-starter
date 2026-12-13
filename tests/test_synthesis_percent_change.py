"""Independent synthetic controls for a declared relative-change comparison."""

import copy
import json
from pathlib import Path
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from synthesis_percent_change import compare_percent_change  # noqa: E402


FIXTURE = ROOT / "examples" / "synthesis-percent-change" / "synthetic-timing.json"
BASE = json.loads(FIXTURE.read_text(encoding="utf-8"))


def packet(before="200", after="150", reported="25.0"):
    p = copy.deepcopy(BASE)
    p["before"].update(value=before, precision="exact")
    p["after"].update(value=after, precision="exact")
    p["reported_percent"]["value"] = reported
    return p


def test_ratio_and_rounding_are_separate_from_source_validity():
    result = compare_percent_change(packet())
    assert result["status"] == "COMPATIBLE"
    assert result["point_percent_from_displayed_values"]["exact"] == "25"
    assert compare_percent_change(packet(reported="24.0"))["status"] == "REVIEW_NEEDED"


def test_displayed_means_can_reconcile_after_rounding():
    result = compare_percent_change(BASE)
    assert result["status"] == "COMPATIBLE"
    exact = packet("90.1", "72.1", "19.9")
    result_exact = compare_percent_change(exact)
    assert result_exact["status"] == "REVIEW_NEEDED"
    assert result_exact["point_percent_from_displayed_values"]["exact"] == "18000/901"


def test_cautious_boundary_tie():
    p = packet("1000", "799.5", "20.0")
    result = compare_percent_change(p)
    assert result["status"] == "COMPATIBLE"
    assert result["point_percent_from_displayed_values"]["exact"] == "401/20"


def test_direction_is_not_inferred():
    p = packet("100", "125", "25.0")
    assert compare_percent_change(p)["status"] == "REVIEW_NEEDED"
    p["kind"] = "relative_increase_percent"
    assert compare_percent_change(p)["status"] == "COMPATIBLE"
    p["kind"] = "percentage_point_change"
    assert compare_percent_change(p)["status"] == "HOLD"


def test_scope_gate_and_pairwise_estimator_refusal():
    p = packet()
    p["scope_match"] = "different"
    assert compare_percent_change(p)["status"] == "NOT_COMPARABLE"
    p["scope_match"] = "unknown"
    assert compare_percent_change(p)["status"] == "HOLD"
    p["scope_match"] = "same"
    p["scope"]["aggregation"] = "mean_of_individual_reductions"
    assert compare_percent_change(p)["status"] == "HOLD"


@pytest.mark.parametrize("before", ["0", "-20", 100, "1e4", "1,000", "NaN", "10.0000000000001"])
def test_invalid_values_do_not_become_a_pass(before):
    assert compare_percent_change(packet(before=before))["status"] == "HOLD"


def test_after_zero_is_allowed():
    result = compare_percent_change(packet("100", "0", "100.0"))
    assert result["status"] == "COMPATIBLE"


def test_unverified_precision_and_missing_locator_hold():
    p = packet()
    p["before"]["precision"] = "not_reported"
    assert compare_percent_change(p)["status"] == "HOLD"
    p["before"]["precision"] = "exact"
    p["before"]["locator"] = ""
    assert compare_percent_change(p)["status"] == "HOLD"


def test_cli_and_duplicate_json_keys(tmp_path):
    cmd = [sys.executable, str(ROOT / "scripts" / "synthesis_percent_change.py")]
    good = subprocess.run([*cmd, str(FIXTURE)], check=True, capture_output=True, text=True)
    assert json.loads(good.stdout)["status"] == "COMPATIBLE"
    bad = tmp_path / "mismatch.json"
    bad.write_text(json.dumps(packet(reported="23.0")), encoding="utf-8")
    mismatch = subprocess.run([*cmd, str(bad)], check=False, capture_output=True, text=True)
    assert mismatch.returncode == 1
    assert json.loads(mismatch.stdout)["status"] == "REVIEW_NEEDED"
    bad.write_text('{"schema":"untrusted-first","schema":"synthesis-percent-change/v1"}', encoding="utf-8")
    duplicate = subprocess.run([*cmd, str(bad)], check=False, capture_output=True, text=True)
    assert duplicate.returncode == 2
    assert json.loads(duplicate.stdout)["status"] == "HOLD"
