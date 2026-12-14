#!/usr/bin/env python3
"""keep-green.py -- save the work every time the tests go green, so a later edit
cannot silently throw a working fix away.

WHAT IT IS. A small wrapper around your normal test command. Run it instead of
the bare command:

    python scripts/keep-green.py check -- python -m pytest -q

If the tests pass, it saves a snapshot of every file in the project (inside git,
without touching your files, your staging area or your branch). If the tests
fail, and an earlier snapshot on the same commit passed, it says LOST-GREEN and
prints the two commands to see what changed since then and to get it back.

WHY IT EXISTS. Agents often reach a working fix, keep editing, and end on a
broken one. Measured: Gwon et al. (arXiv:2612.08921) replayed 444 coding-agent
runs on 111 real GitHub issues; 13 of the 193 runs that ended UNRESOLVED had
produced a resolving patch earlier in the same run and then lost it. Separately,
Atlow et al. (arXiv:2612.14604) found that a fix which went green once still let
the original error come back in 3.0% of runs when the test was repeated 100+
times -- so "the same code was green before and is red now" is worth reporting
as its own case (a flaky test), not as a lost fix.

USAGE
    python scripts/keep-green.py check -- <test command ...>
    python scripts/keep-green.py list
    python scripts/keep-green.py --selftest     # prove it fires, and does not

    Examples of <test command>:
        python -m pytest -q
        Rscript -e "testthat::test_dir('tests')"
        npm test

    --repo PATH     project folder (default: the current folder)
    --timeout SECS  stop the test command after this long (default 3600) ->
                    INCONCLUSIVE
    --json          machine-readable output

VERDICTS -- the same three-way shape the rest of this kit uses.
    GREEN          0   the test command passed now; a snapshot was saved
    LOST-GREEN     1   the tests fail now, and a snapshot on this commit passed
                       earlier with different files: the fix is recoverable
    RED            1   the tests fail now and there is nothing to recover: no
                       green snapshot on this commit, or the files are IDENTICAL
                       to one that passed (the test is flaky or depends on
                       something outside the project)
    INCONCLUSIVE   2   could not tell: not a git project, no commit yet, the
                       command could not start or timed out, or pytest found
                       no tests (exit code 5). Never reported as a pass.

WHERE SNAPSHOTS LIVE. As commits under refs/keep-green/ in your own .git folder.
They are not on any branch, do not appear in `git log`, and a normal `git push`
does not send them. `git push --mirror` WOULD send them. To delete them all:
    git for-each-ref --format="%(refname)" refs/keep-green/ | xargs -n1 git update-ref -d

WHAT IT DOES NOT CHECK, named rather than implied.
  - It saves what passed, not what is right: green tests can still be weak tests
    (pair with blank-and-rerun.py and pass-to-pass.py).
  - Files ignored by .gitignore are not in the snapshot (that is usually data and
    build output; it is also where a secret .env should be).
  - Only snapshots taken on the CURRENT commit are compared. After you commit,
    the earlier snapshots stay but are no longer offered.
  - "Passed" means the command exited 0. A command that exits 0 on failure (for
    example piped through `| tail`) looks green.
  - It only knows about test runs that went through it. A green run the agent
    did with the bare test command was not saved.
  - Restoring writes the snapshot's files back; files created after the snapshot
    are left in place. Read `git status` afterwards.

Offline, standard library only, needs git on PATH, no API key, no model call.
MIT-licensed.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

VERSION = "1.0.0"

VERDICT_CODE = dict([("GREEN", 0), ("LOST-GREEN", 1), ("RED", 1), ("INCONCLUSIVE", 2)])
REF_PREFIX = "refs/keep-green/"
PYTEST_NO_TESTS = 5
# Snapshots are local commits; give them a fixed identity so no git config is needed.
SNAPSHOT_IDENTITY = dict(GIT_AUTHOR_NAME="keep-green", GIT_AUTHOR_EMAIL="keep-green",
                         GIT_COMMITTER_NAME="keep-green", GIT_COMMITTER_EMAIL="keep-green")


class GitError(Exception):
    pass


def _git(repo, *args, env=None) -> str:
    try:
        r = subprocess.run(["git", "-C", repo] + list(args), capture_output=True,
                           text=True, env=env, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise GitError("git %s: %s" % (args[0], exc))
    if r.returncode != 0:
        raise GitError("git %s: %s" % (args[0], (r.stderr or r.stdout).strip()))
    return r.stdout.strip()


def repo_state(repo: str):
    """(top-level folder, HEAD sha) or raise GitError."""
    top = _git(repo, "rev-parse", "--show-toplevel")
    head = _git(top, "rev-parse", "--verify", "HEAD^{commit}")
    return top, head


def worktree_tree(top: str) -> str:
    """Tree id of every non-ignored file as it is on disk; real index untouched."""
    tmp = tempfile.mkdtemp(prefix="keep-green-")
    try:
        env = dict(os.environ, GIT_INDEX_FILE=os.path.join(tmp, "index"))
        _git(top, "read-tree", "HEAD", env=env)
        _git(top, "add", "-A", "--", ".", env=env)
        return _git(top, "write-tree", env=env)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def snapshots(top: str, head: str):
    """Snapshots taken on this HEAD, oldest first: [{ref, commit, tree}]."""
    out = _git(top, "for-each-ref", "--sort=refname",
               "--format=%(refname) %(objectname) %(tree) %(parent)", REF_PREFIX)
    found = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) == 4 and parts[3] == head:
            found.append(dict(ref=parts[0], commit=parts[1], tree=parts[2]))
    return found


def save_snapshot(top: str, head: str, tree: str, command: str) -> str:
    previous = snapshots(top, head)
    if previous and previous[-1]["tree"] == tree:
        return previous[-1]["commit"]  # nothing changed since the last green run
    env = dict(os.environ, **SNAPSHOT_IDENTITY)
    commit = _git(top, "commit-tree", "--no-gpg-sign", tree, "-p", head,
                  "-m", "keep-green snapshot (tests passed): %s" % command, env=env)
    stamp = "%020d" % time.time_ns()  # fixed width, so refname order is time order
    _git(top, "update-ref", REF_PREFIX + stamp, commit)
    return commit


def run_tests(top: str, command, timeout: float):
    """(exit code or None, problem text)."""
    try:
        r = subprocess.run(command, cwd=top, timeout=timeout)
    except FileNotFoundError:
        return None, "the test command could not start (not found): %s" % command[0]
    except OSError as exc:
        return None, "the test command could not start: %s" % exc
    except subprocess.TimeoutExpired:
        return None, "the test command did not finish within %g seconds" % timeout
    if r.returncode == PYTEST_NO_TESTS and any("pytest" in part for part in command):
        return None, "pytest collected no tests (exit code 5)"
    return r.returncode, ""


def check(repo: str, command, timeout: float = 3600) -> dict:
    cmd_text = " ".join(command)
    result = dict(version=VERSION, verdict="INCONCLUSIVE", reason="", command=cmd_text,
                  exit_code=None, snapshot=None, restore=None)
    if not command:
        result["reason"] = "no test command given (put it after --)"
        return result
    try:
        top, head = repo_state(repo)
    except GitError as exc:
        result["reason"] = "not a git project with at least one commit (%s)" % exc
        return result
    code, problem = run_tests(top, command, timeout)
    result["exit_code"] = code
    if code is None:
        result["reason"] = problem
        return result
    try:
        tree = worktree_tree(top)
        if code == 0:
            result["snapshot"] = save_snapshot(top, head, tree, cmd_text)
            result["verdict"] = "GREEN"
            result["reason"] = "the tests passed; snapshot saved"
            return result
        earlier = snapshots(top, head)
    except GitError as exc:
        result["reason"] = "the snapshot step failed (%s)" % exc
        return result
    result["verdict"] = "RED"
    if not earlier:
        result["reason"] = ("the tests fail (exit %d) and no earlier run on this commit "
                            "passed through keep-green, so there is nothing to recover" % code)
    elif any(s["tree"] == tree for s in earlier):
        result["reason"] = ("the tests fail (exit %d) on files IDENTICAL to a snapshot that "
                            "passed: the test is flaky or depends on something outside "
                            "the project" % code)
    else:
        last = earlier[-1]["commit"]
        result["verdict"] = "LOST-GREEN"
        result["snapshot"] = last
        result["restore"] = dict(see="git diff %s" % last,
                                 restore="git restore --source=%s --worktree -- ." % last)
        result["reason"] = ("the tests fail (exit %d), but %d earlier run(s) on this commit "
                            "passed; the last green state is saved" % (code, len(earlier)))
    return result


def report(result: dict) -> int:
    print()
    print("keep-green v%s" % result["version"])
    print("%s: %s" % (result["verdict"], result["reason"]))
    if result["verdict"] == "GREEN":
        print("  snapshot %s" % result["snapshot"])
    if result["verdict"] == "LOST-GREEN":
        print("  What changed since it was green:  %s" % result["restore"]["see"])
        print("  Put the green files back:         %s" % result["restore"]["restore"])
        print("Look before you restore: the later edits may hold something you want.")
    if result["verdict"] in ("LOST-GREEN", "RED"):
        print("If a test is wrong, say so; never skip, delete or loosen it to get green.")
    return VERDICT_CODE[result["verdict"]]


def list_snapshots(repo: str) -> int:
    try:
        top, head = repo_state(repo)
        found = snapshots(top, head)
    except GitError as exc:
        print("INCONCLUSIVE: not a git project with at least one commit (%s)" % exc)
        return VERDICT_CODE["INCONCLUSIVE"]
    print("keep-green v%s: %d snapshot(s) on commit %s" % (VERSION, len(found), head[:12]))
    for s in found:
        print("  %s  %s" % (s["commit"], s["ref"][len(REF_PREFIX):]))
    return 0


# --------------------------------------------------------------------------
# Selftest -- BOTH DIRECTIONS, plus the inconclusive ones.
# --------------------------------------------------------------------------

# The "test suite" used by the selftest and the tests: passes when code.txt says good.
FAKE_SUITE = [sys.executable, "-c",
              "import sys; sys.exit(0 if open('code.txt').read().strip() == 'good' else 1)"]


def make_fixture_repo(path: str) -> str:
    os.makedirs(path, exist_ok=True)
    env = dict(os.environ, **SNAPSHOT_IDENTITY)
    for args in (["init", "-q"], ["config", "core.autocrlf", "false"]):
        subprocess.run(["git", "-C", path] + args, check=True, capture_output=True)
    with open(os.path.join(path, "code.txt"), "w") as fh:
        fh.write("buggy\n")
    subprocess.run(["git", "-C", path, "add", "-A"], check=True, capture_output=True)
    subprocess.run(["git", "-C", path, "commit", "-q", "--no-gpg-sign", "--no-verify",
                    "-m", "start"], check=True, capture_output=True, env=env)
    return path


def _write(repo: str, text: str):
    with open(os.path.join(repo, "code.txt"), "w") as fh:
        fh.write(text + "\n")


def selftest() -> int:
    failures = []

    def want(label, got, verdict):
        if got["verdict"] != verdict:
            failures.append("%s gave %s, not %s (%s)" % (label, got["verdict"], verdict, got["reason"]))

    with tempfile.TemporaryDirectory() as tmp:
        repo = make_fixture_repo(os.path.join(tmp, "proj"))
        want("red with no earlier green run", check(repo, FAKE_SUITE), "RED")
        _write(repo, "good")
        want("green run", check(repo, FAKE_SUITE), "GREEN")
        want("same green files, run again", check(repo, FAKE_SUITE), "GREEN")
        if len(snapshots(*repo_state(repo))) != 1:
            failures.append("an unchanged green run made a second snapshot")
        _write(repo, "broken again")
        lost = check(repo, FAKE_SUITE)
        want("edited after green, now red", lost, "LOST-GREEN")
        if lost["verdict"] == "LOST-GREEN":
            subprocess.run(lost["restore"]["restore"].split(), cwd=repo, capture_output=True)
            want("after restoring the snapshot", check(repo, FAKE_SUITE), "GREEN")
        flaky = [sys.executable, "-c", "import sys; sys.exit(1)"]
        want("red on files identical to a green snapshot", check(repo, flaky), "RED")
        want("not a git project", check(os.path.join(tmp, "nowhere"), FAKE_SUITE), "INCONCLUSIVE")
        want("command cannot start", check(repo, ["no-such-test-runner-xyz"]), "INCONCLUSIVE")
    if failures:
        for f in failures:
            print("SELFTEST FAIL: %s" % f)
        return VERDICT_CODE["RED"]
    print("selftest OK -- a passing run is GREEN and saved once; red after green is")
    print("LOST-GREEN and the snapshot restores to green; red with nothing to recover")
    print("(or on identical files) is RED; no git project or a command that cannot")
    print("start is INCONCLUSIVE.")
    return VERDICT_CODE["GREEN"]


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    command = []
    if "--" in argv:
        cut = argv.index("--")
        argv, command = argv[:cut], argv[cut + 1:]
    ap = argparse.ArgumentParser(
        description="Save the project every time the tests go green; say LOST-GREEN "
                    "when a later edit breaks a fix that had worked.",
        epilog="Verdicts: GREEN=0, LOST-GREEN=1, RED=1, INCONCLUSIVE=2.",
    )
    ap.add_argument("action", nargs="?", choices=("check", "list"))
    ap.add_argument("--repo", default=".", help="project folder (default: current folder)")
    ap.add_argument("--timeout", type=float, default=3600, help="seconds before INCONCLUSIVE")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true", help="prove it fires, and that it does not")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if args.action == "list":
        return list_snapshots(args.repo)
    if args.action != "check":
        ap.error("give an action: check -- <test command>, or list (or --selftest)")
    result = check(args.repo, command, args.timeout)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
        return VERDICT_CODE[result["verdict"]]
    return report(result)


if __name__ == "__main__":
    sys.exit(main())
