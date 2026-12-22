"""Tests for scripts/keep-green.py (2026-12-14 research-log practice).

House rule: BOTH directions. The case this suite exists for is the quiet one:
a fix that went green, then a later edit broke it (LOST-GREEN, and the snapshot
really restores it). The GREEN and RED cases beside it stop the tool crying wolf,
and the snapshot must never touch the user's files, staging area or branch.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "scripts" / "keep-green.py"


@pytest.fixture(scope="module")
def kg():
    spec = importlib.util.spec_from_file_location("keep_green", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def repo(kg, tmp_path):
    return kg.make_fixture_repo(str(tmp_path / "proj"))


def _git(repo, *args):
    return subprocess.run(["git", "-C", repo] + list(args), capture_output=True,
                          text=True, check=True).stdout.strip()


def _write(repo, name, text):
    (Path(repo) / name).write_text(text + "\n", encoding="utf-8")


def test_selftest_passes():
    r = subprocess.run([sys.executable, str(SCRIPT_PATH), "--selftest"],
                       capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stdout + r.stderr


def test_green_run_saves_one_snapshot(kg, repo):
    _write(repo, "code.txt", "good")
    assert kg.check(repo, kg.FAKE_SUITE)["verdict"] == "GREEN"
    assert kg.check(repo, kg.FAKE_SUITE)["verdict"] == "GREEN"
    assert len(kg.snapshots(*kg.repo_state(repo))) == 1


def test_red_with_no_earlier_green_is_red(kg, repo):
    out = kg.check(repo, kg.FAKE_SUITE)
    assert out["verdict"] == "RED"
    assert out["exit_code"] == 1
    assert "nothing to recover" in out["reason"]


def test_edit_after_green_is_lost_green_and_restores(kg, repo):
    _write(repo, "code.txt", "good")
    green = kg.check(repo, kg.FAKE_SUITE)
    _write(repo, "code.txt", "refactored and broken")
    out = kg.check(repo, kg.FAKE_SUITE)
    assert out["verdict"] == "LOST-GREEN"
    assert out["snapshot"] == green["snapshot"]
    subprocess.run(out["restore"]["restore"].split(), cwd=repo, check=True, capture_output=True)
    assert (Path(repo) / "code.txt").read_text(encoding="utf-8").strip() == "good"
    assert kg.check(repo, kg.FAKE_SUITE)["verdict"] == "GREEN"


def test_lost_green_points_at_the_latest_green_state(kg, repo):
    _write(repo, "code.txt", "good")
    kg.check(repo, kg.FAKE_SUITE)
    _write(repo, "notes.txt", "second green state")
    second = kg.check(repo, kg.FAKE_SUITE)
    _write(repo, "code.txt", "broken")
    out = kg.check(repo, kg.FAKE_SUITE)
    assert out["verdict"] == "LOST-GREEN"
    assert out["snapshot"] == second["snapshot"]
    assert "2 earlier run(s)" in out["reason"]


def test_red_on_identical_files_is_flaky_not_lost(kg, repo):
    _write(repo, "code.txt", "good")
    kg.check(repo, kg.FAKE_SUITE)
    out = kg.check(repo, [sys.executable, "-c", "import sys; sys.exit(1)"])
    assert out["verdict"] == "RED"
    assert "IDENTICAL" in out["reason"]


def test_snapshot_includes_untracked_but_not_ignored_files(kg, repo):
    _write(repo, ".gitignore", "secret.env")
    _write(repo, "new_module.py", "x = 1")
    _write(repo, "secret.env", "TOKEN=do-not-save")
    _write(repo, "code.txt", "good")
    snap = kg.check(repo, kg.FAKE_SUITE)["snapshot"]
    files = _git(repo, "ls-tree", "-r", "--name-only", snap).splitlines()
    assert "new_module.py" in files
    assert "secret.env" not in files


def test_snapshot_leaves_files_index_and_branch_alone(kg, repo):
    branch_before = _git(repo, "rev-parse", "HEAD")
    _write(repo, "code.txt", "good")
    _write(repo, "untracked.py", "y = 2")
    kg.check(repo, kg.FAKE_SUITE)
    assert _git(repo, "rev-parse", "HEAD") == branch_before
    assert _git(repo, "diff", "--cached", "--name-only") == ""
    status = subprocess.run(["git", "-C", repo, "status", "--porcelain"], capture_output=True,
                            text=True, check=True).stdout.splitlines()
    assert sorted(status) == [" M code.txt", "?? untracked.py"]
    assert len(_git(repo, "log", "--branches", "--format=%H").splitlines()) == 1


def test_snapshots_on_an_older_commit_are_not_offered(kg, repo):
    _write(repo, "code.txt", "good")
    kg.check(repo, kg.FAKE_SUITE)
    _git(repo, "add", "-A")
    subprocess.run(["git", "-C", repo, "-c", "user.name=t", "-c", "user.email=t",
                    "commit", "-q", "--no-gpg-sign", "--no-verify", "-m", "fix"],
                   check=True, capture_output=True)
    _write(repo, "code.txt", "broken")
    assert kg.check(repo, kg.FAKE_SUITE)["verdict"] == "RED"


def test_inconclusive_cases(kg, repo, tmp_path):
    assert kg.check(str(tmp_path / "missing"), kg.FAKE_SUITE)["verdict"] == "INCONCLUSIVE"
    assert kg.check(repo, ["no-such-test-runner-xyz"])["verdict"] == "INCONCLUSIVE"
    assert kg.check(repo, [])["verdict"] == "INCONCLUSIVE"
    slow = [sys.executable, "-c", "import time; time.sleep(30)"]
    assert kg.check(repo, slow, timeout=1)["verdict"] == "INCONCLUSIVE"


def test_pytest_collecting_no_tests_is_inconclusive(kg, repo):
    out = kg.check(repo, [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"])
    assert out["verdict"] == "INCONCLUSIVE"
    assert "no tests" in out["reason"]


def test_cli_exit_codes_and_json(kg, repo):
    base = [sys.executable, str(SCRIPT_PATH), "--repo", repo]
    r = subprocess.run(base + ["--json", "check", "--"] + kg.FAKE_SUITE,
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 1, r.stdout + r.stderr
    assert json.loads(r.stdout)["verdict"] == "RED"
    _write(repo, "code.txt", "good")
    r = subprocess.run(base + ["check", "--"] + kg.FAKE_SUITE,
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "GREEN" in r.stdout, r.stdout + r.stderr
    r = subprocess.run(base + ["list"], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0 and "1 snapshot(s)" in r.stdout


def test_cli_without_action_is_a_usage_error():
    r = subprocess.run([sys.executable, str(SCRIPT_PATH)], capture_output=True, text=True,
                       timeout=60)
    assert r.returncode == 2
