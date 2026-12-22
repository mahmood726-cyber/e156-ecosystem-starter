"""Tests for scripts/tested-after-edit.py (2026-12-13 research-log practice).

House rule: BOTH directions. The cases this suite exists for are the quiet ones:
code edited after the last test run, a red last run, a run that never returned.
The TESTED cases beside them are what stop the tool flagging everything.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "scripts" / "tested-after-edit.py"


@pytest.fixture(scope="module")
def tae():
    spec = importlib.util.spec_from_file_location("tested_after_edit", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _write(tmp_path: Path, events, name="session.jsonl") -> str:
    path = tmp_path / name
    path.write_text("\n".join(json.dumps(e) for e in events) + "\n", encoding="utf-8")
    return str(path)


def test_selftest_passes():
    r = subprocess.run([sys.executable, str(SCRIPT_PATH), "--selftest"],
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stdout + r.stderr


def test_green_run_after_last_edit_is_tested(tae, tmp_path):
    ev = [tae._use(1, "Edit", file_path="R/pool.R"), tae._res(1),
          tae._use(2, "Bash", command="Rscript -e 'testthat::test_dir(\"tests\")'"), tae._res(2, "OK")]
    assert tae.check(_write(tmp_path, ev))["verdict"] == "TESTED"


def test_edit_after_last_run_is_untested(tae, tmp_path):
    ev = [tae._use(1, "Edit", file_path="pool.py"), tae._res(1),
          tae._use(2, "Bash", command="pytest -q"), tae._res(2, "5 passed"),
          tae._use(3, "MultiEdit", file_path="pool.py"), tae._res(3)]
    out = tae.check(_write(tmp_path, ev))
    assert out["verdict"] == "UNTESTED"
    assert out["last_edit"]["tool"] == "MultiEdit"


def test_red_last_run_is_untested_even_if_an_earlier_run_was_green(tae, tmp_path):
    ev = [tae._use(1, "Edit", file_path="pool.py"), tae._res(1),
          tae._use(2, "Bash", command="pytest"), tae._res(2, "5 passed"),
          tae._use(3, "Bash", command="pytest -k slow"), tae._res(3, "Exit code 1", True)]
    assert tae.check(_write(tmp_path, ev))["verdict"] == "UNTESTED"


def test_exit_code_text_without_error_flag_is_failed(tae, tmp_path):
    ev = [tae._use(1, "Write", file_path="pool.py"), tae._res(1),
          tae._use(2, "Bash", command="pytest"), tae._res(2, "Exit code 2\nerror", False)]
    assert tae.check(_write(tmp_path, ev))["verdict"] == "UNTESTED"


def test_run_without_result_is_untested(tae, tmp_path):
    ev = [tae._use(1, "Edit", file_path="pool.py"), tae._res(1),
          tae._use(2, "Bash", command="python -m pytest")]
    out = tae.check(_write(tmp_path, ev))
    assert out["verdict"] == "UNTESTED"
    assert "no result" in out["reason"]


def test_non_test_shell_command_does_not_count(tae, tmp_path):
    ev = [tae._use(1, "Edit", file_path="pool.py"), tae._res(1),
          tae._use(2, "Bash", command="python pool.py"), tae._res(2)]
    assert tae.check(_write(tmp_path, ev))["verdict"] == "UNTESTED"


def test_extra_test_pattern_is_honoured(tae, tmp_path):
    ev = [tae._use(1, "Edit", file_path="pool.c"), tae._res(1),
          tae._use(2, "Bash", command="make check"), tae._res(2)]
    path = _write(tmp_path, ev)
    assert tae.check(path)["verdict"] == "UNTESTED"
    assert tae.check(path, [r"\bmake\s+check\b"])["verdict"] == "TESTED"


def test_doc_edit_after_green_run_does_not_reopen(tae, tmp_path):
    ev = [tae._use(1, "Edit", file_path="pool.py"), tae._res(1),
          tae._use(2, "Bash", command="pytest"), tae._res(2),
          tae._use(3, "Edit", file_path="README.md"), tae._res(3)]
    assert tae.check(_write(tmp_path, ev))["verdict"] == "TESTED"


def test_only_doc_edits_is_inconclusive(tae, tmp_path):
    ev = [tae._use(1, "Write", file_path="NOTES.txt"), tae._res(1)]
    assert tae.check(_write(tmp_path, ev))["verdict"] == "INCONCLUSIVE"


def test_missing_and_non_transcript_files_are_inconclusive(tae, tmp_path):
    assert tae.check(str(tmp_path / "nope.jsonl"))["verdict"] == "INCONCLUSIVE"
    junk = tmp_path / "junk.jsonl"
    junk.write_text("not json\n{\"a\": 1}\n", encoding="utf-8")
    assert tae.check(str(junk))["verdict"] == "INCONCLUSIVE"


def test_torn_line_does_not_hide_later_events(tae, tmp_path):
    path = tmp_path / "torn.jsonl"
    lines = [json.dumps(tae._use(1, "Edit", file_path="pool.py")), '{"type": "assist',
             json.dumps(tae._res(1)), json.dumps(tae._use(2, "Bash", command="pytest")),
             json.dumps(tae._res(2, "Exit code 1", True))]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert tae.check(str(path))["verdict"] == "UNTESTED"


def test_list_shaped_result_content_is_read(tae, tmp_path):
    res = dict(type="user", message=dict(role="user", content=[dict(
        type="tool_result", tool_use_id="t2", content=[dict(type="text", text="Exit code 1")])]))
    ev = [tae._use(1, "Edit", file_path="pool.py"), tae._res(1),
          tae._use(2, "Bash", command="pytest"), res]
    assert tae.check(_write(tmp_path, ev))["verdict"] == "UNTESTED"


@pytest.mark.parametrize("args,code", [([], 1), (["--json"], 1)])
def test_cli_exit_codes(tae, tmp_path, args, code):
    ev = [tae._use(1, "Edit", file_path="pool.py"), tae._res(1)]
    r = subprocess.run([sys.executable, str(SCRIPT_PATH), _write(tmp_path, ev)] + args,
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == code, r.stdout + r.stderr
    if "--json" in args:
        assert json.loads(r.stdout)["verdict"] == "UNTESTED"


def test_cli_bad_pattern_is_inconclusive(tae, tmp_path):
    ev = [tae._use(1, "Edit", file_path="pool.py"), tae._res(1),
          tae._use(2, "Bash", command="pytest"), tae._res(2)]
    r = subprocess.run([sys.executable, str(SCRIPT_PATH), _write(tmp_path, ev), "--test-pattern", "("],
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 2
    assert "bad --test-pattern" in r.stdout
