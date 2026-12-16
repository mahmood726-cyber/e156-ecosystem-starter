"""Tests for scripts/trace-numbers.py (2026-12-11 research-log practice).

House rule: BOTH directions. The cases this suite exists for are a report number
that no output file holds (mistyped, sign-reversed, invented); the TRACED cases
beside them, and the skip cases, are what stop the tool flagging everything.
Offline; every output file is written to tmp_path.
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "scripts" / "trace-numbers.py"

OUTPUT_CSV = "estimate,lower,upper,k,n,i2\n-0.2876,-0.4512,-0.1240,14,12758,0.4731\n"


@pytest.fixture(scope="module")
def tn():
    spec = importlib.util.spec_from_file_location("trace_numbers", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def outputs(tmp_path):
    d = tmp_path / "results"
    d.mkdir()
    (d / "pooled.csv").write_text(OUTPUT_CSV, encoding="utf-8")
    return d


def _verdict(tn, report_text, outputs, **kw):
    return tn.trace(report_text, [str(outputs)], **kw)


def test_rounded_values_are_traced(tn, outputs):
    r = _verdict(tn, "Pooled log OR -0.29 (-0.45 to -0.12) from 14 trials.\n", outputs)
    assert r["verdict"] == "TRACED", r
    assert [row["text"] for row in r["traced"]] == ["-0.29", "-0.45", "-0.12", "14"]


def test_a_mistyped_number_is_untraced(tn, outputs):
    r = _verdict(tn, "Pooled log OR -0.39 (-0.45 to -0.12).\n", outputs)
    assert r["verdict"] == "UNTRACED"
    assert [row["text"] for row in r["untraced"]] == ["-0.39"]
    assert r["untraced"][0]["line"] == 1


def test_a_reversed_sign_is_untraced(tn, outputs):
    assert _verdict(tn, "Pooled log OR 0.29.\n", outputs)["verdict"] == "UNTRACED"


def test_extra_precision_in_the_report_must_also_match(tn, outputs):
    # the output holds -0.2876; claiming -0.2880 is more precise than the truth
    assert _verdict(tn, "Estimate -0.2880.\n", outputs)["verdict"] == "UNTRACED"
    assert _verdict(tn, "Estimate -0.2876.\n", outputs)["verdict"] == "TRACED"


def test_percent_matches_a_proportion_or_a_percentage(tn, outputs):
    assert _verdict(tn, "I2 was 47.3%.\n", outputs)["verdict"] == "TRACED"
    assert _verdict(tn, "I2 was 52.0%.\n", outputs)["verdict"] == "UNTRACED"


def test_thousands_separators(tn, outputs):
    assert _verdict(tn, "12,758 patients.\n", outputs)["verdict"] == "TRACED"
    assert _verdict(tn, "12,857 patients.\n", outputs)["verdict"] == "UNTRACED"


def test_identifiers_dates_and_labels_are_not_numbers(tn, outputs):
    text = (
        "## 2. Methods\n"
        "10. Searched 2026-12-01 at 09:30 for NCT01234567 (arXiv:2612.15554, v1.0.0),\n"
        "see Table 12, Figure 3b and https://example.org/x/4567 [23].\n"
        "Estimate -0.29 (95% CI -0.45 to -0.12), p < 0.001, in 2025.\n"
    )
    r = _verdict(tn, text, outputs)
    assert r["verdict"] == "TRACED", [row["text"] for row in r["untraced"]]
    assert [row["text"] for row in r["traced"]] == ["-0.29", "-0.45", "-0.12"]


def test_thresholds_small_integers_and_years_are_listed_as_skipped(tn, outputs):
    r = _verdict(tn, "In 3 of 5 runs (2024), p < 0.001 and -0.29.\n", outputs)
    kinds = sorted(row["skipped"] for row in r["skipped"])
    assert kinds == ["small whole number", "small whole number", "threshold", "year"]
    assert r["verdict"] == "TRACED"


def test_fenced_code_and_no_trace_lines_are_exempt(tn, outputs):
    text = (
        "```\nx = 0.987\n```\n"
        "A protocol constant 0.654 <!-- no-trace -->\n"
        "Estimate -0.29.\n"
    )
    assert _verdict(tn, text, outputs)["verdict"] == "TRACED"


def test_ignore_value(tn, outputs):
    text = "Seed 4242, estimate -0.29.\n"
    assert _verdict(tn, text, outputs)["verdict"] == "UNTRACED"
    assert _verdict(tn, text, outputs, ignore_values=["4242"])["verdict"] == "TRACED"


def test_scientific_notation_in_outputs(tn, tmp_path):
    (tmp_path / "p.txt").write_text("p = 2.31e-05\nse 1.2E+01\n", encoding="utf-8")
    assert tn.trace("p was 0.0000231; SE 12.0\n", [str(tmp_path)])["verdict"] == "TRACED"


def test_no_output_file_is_inconclusive_not_a_pass(tn, tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    assert tn.trace("Estimate -0.29.\n", [str(empty)])["verdict"] == "INCONCLUSIVE"
    assert tn.trace("Estimate -0.29.\n", [str(tmp_path / "missing.csv")])["verdict"] == "INCONCLUSIVE"


def test_binary_outputs_are_not_read(tn, tmp_path):
    (tmp_path / "plot.png").write_bytes(b"\x89PNG\r\n\x1a\n\x00\x00-0.29")
    r = tn.trace("Estimate -0.29.\n", [str(tmp_path)])
    assert r["verdict"] == "INCONCLUSIVE"
    assert r["problems"]


def test_a_report_with_no_checkable_number_is_inconclusive(tn, outputs):
    assert _verdict(tn, "We included 3 trials in 2026.\n", outputs)["verdict"] == "INCONCLUSIVE"


def test_cli_exit_codes(tmp_path, outputs):
    good = tmp_path / "good.md"
    good.write_text("Estimate -0.29 from 14 trials.\n", encoding="utf-8")
    bad = tmp_path / "bad.md"
    bad.write_text("Estimate -0.31 from 14 trials.\n", encoding="utf-8")
    run = lambda rep: subprocess.run(
        [sys.executable, str(SCRIPT_PATH), str(rep), "--outputs", str(outputs)],
        capture_output=True, text=True)
    assert run(good).returncode == 0
    r = run(bad)
    assert r.returncode == 1 and "UNTRACED" in r.stdout


def test_selftest_passes():
    r = subprocess.run([sys.executable, str(SCRIPT_PATH), "--selftest"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
