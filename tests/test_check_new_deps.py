"""Tests for scripts/check-new-deps.py (2026-12-10 research-log practice).

House rule: BOTH directions. The cases this suite exists for are an invented
package name and a freshly registered one; the CLEAN cases beside them are what
stop the tool flagging everything. No test touches the network: the registry
is the script's own offline stand-in.
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = REPO_ROOT / "scripts" / "check-new-deps.py"


@pytest.fixture(scope="module")
def deps():
    spec = importlib.util.spec_from_file_location("check_new_deps", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _verdict(deps, wanted, **kw):
    rows = deps.check_names(wanted, deps.fake_registry, deps.NOW, **kw)
    return deps.build_result(rows)


def test_a_real_old_package_is_clean(deps):
    r = _verdict(deps, [("pypi", "requests"), ("cran", "metafor")])
    assert r["verdict"] == "CLEAN"
    assert [row["status"] for row in r["rows"]] == ["OK", "OK"]


def test_an_invented_name_is_flagged(deps):
    r = _verdict(deps, [("pypi", "requests"), ("pypi", "requests-pro-auth-helper")])
    assert r["verdict"] == "DEFECTS-FOUND"
    assert {row["name"]: row["status"] for row in r["rows"]}["requests-pro-auth-helper"] == "MISSING"


def test_a_freshly_registered_name_is_flagged(deps):
    r = _verdict(deps, [("pypi", "fresh-pkg")])
    assert r["verdict"] == "DEFECTS-FOUND"
    assert r["rows"][0]["status"] == "TOO-NEW"


def test_the_age_threshold_is_respected(deps):
    # fresh-pkg is 4 days old on NOW: a 3-day threshold lets it through
    assert _verdict(deps, [("pypi", "fresh-pkg")], min_age_days=3)["verdict"] == "CLEAN"


def test_a_name_with_no_releases_is_flagged(deps):
    assert _verdict(deps, [("pypi", "empty-pkg")])["rows"][0]["status"] == "NO-RELEASES"


def test_an_unreachable_registry_is_inconclusive_not_a_pass(deps):
    r = _verdict(deps, [("pypi", "requests"), ("pypi", "unreachable-x")])
    assert r["verdict"] == "INCONCLUSIVE"


def test_a_flagged_name_outranks_an_unreachable_one(deps):
    r = _verdict(deps, [("pypi", "unreachable-x"), ("pypi", "made-up-xyz")])
    assert r["verdict"] == "DEFECTS-FOUND"


def test_allow_covers_pep503_spellings(deps):
    r = _verdict(deps, [("pypi", "Fresh_Pkg")], allow=["fresh.pkg"])
    assert r["verdict"] == "CLEAN"
    assert r["rows"][0]["status"] == "ALLOWED"


def test_requirements_parsing(deps):
    text = (
        "# comment\n"
        "-r base.txt\n"
        "-e .\n"
        "Requests>=2.0 \\\n"
        "    --hash=sha256:abc\n"
        "numpy[fast]==2.1; python_version >= '3.10'\n"
        "mylib @ https://example.org/mylib.zip\n"
        "pandas  # trailing comment\n"
    )
    names, unchecked = deps.parse_requirements(text)
    assert names == {"Requests", "numpy", "pandas"}
    assert unchecked == ["mylib @ https://example.org/mylib.zip"]


def test_pyproject_parsing(deps):
    pytest.importorskip("tomllib")
    text = (
        "[project]\n"
        "dependencies = ['scipy>=1.10', 'attrs']\n"
        "[project.optional-dependencies]\n"
        "dev = ['pytest']\n"
        "[dependency-groups]\n"
        "lint = ['ruff', {include-group = 'dev'}]\n"
    )
    names, _ = deps.parse_pyproject(text)
    assert names == {"scipy", "attrs", "pytest", "ruff"}


def test_description_parsing_skips_base_r(deps):
    text = (
        "Package: demo\n"
        "Depends: R (>= 4.1), stats\n"
        "Imports: metafor (>= 4.0),\n"
        "    meta, utils\n"
        "Suggests: testthat\n"
    )
    names, _ = deps.parse_description(text)
    assert names == {"metafor", "meta", "testthat"}


def _git(repo: Path, *args: str):
    subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                    "-c", "commit.gpgsign=false"] + list(args), check=True, capture_output=True)


def test_diff_mode_finds_only_added_names(deps, tmp_path):
    repo = tmp_path / "proj"
    repo.mkdir()
    _git(repo, "init", "-q")
    (repo / "requirements.txt").write_text("requests\n", encoding="utf-8")
    (repo / "DESCRIPTION").write_text("Package: x\nImports: metafor\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-q", "-m", "base")
    (repo / "requirements.txt").write_text("Requests\nhuggingface-cli-tools\n", encoding="utf-8")
    (repo / "DESCRIPTION").write_text("Package: x\nImports: metafor, metaforPlus\n", encoding="utf-8")
    wanted, unchecked, problems = deps.added_names(str(repo), "HEAD")
    assert problems == []
    # "Requests" is the same package as "requests" (PEP 503), so it is not new
    assert wanted == {("pypi", "huggingface-cli-tools"), ("cran", "metaforPlus")}
    rows = deps.check_names(wanted, deps.fake_registry, deps.NOW)
    assert deps.build_result(rows)["verdict"] == "DEFECTS-FOUND"


def test_diff_mode_unknown_ref_is_inconclusive(deps, tmp_path):
    repo = tmp_path / "proj"
    repo.mkdir()
    _git(repo, "init", "-q")
    wanted, _, problems = deps.added_names(str(repo), "no-such-ref")
    assert wanted == set() and problems
    assert deps.build_result([], problems=problems)["verdict"] == "INCONCLUSIVE"


def test_no_new_names_is_clean(deps):
    assert deps.build_result([])["verdict"] == "CLEAN"


def test_selftest_passes():
    r = subprocess.run([sys.executable, str(SCRIPT_PATH), "--selftest"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
