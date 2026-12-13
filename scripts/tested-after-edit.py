#!/usr/bin/env python3
"""tested-after-edit.py -- after an agent session, check that the tests were run
AFTER the agent's last code edit, and that this last run passed.

WHAT IT IS. You give it the transcript of a Claude Code session (the .jsonl file
Claude Code keeps for every session). It finds the agent's LAST edit to a code
file and asks one question: was a test command run after that edit, and did the
last such run pass? "I ran the tests earlier" does not count if code changed
afterwards.

WHY IT EXISTS. Telling an agent to "always re-run the tests" in CLAUDE.md is not
enough, and an agent saying "done" is not evidence. Measured:
  - Ling et al. (arXiv:2612.12229): on 100 SWE-bench Pro tasks, four models
    followed only 38.4-52.5% of the process requirements in their instructions
    (e.g. "run the tests after changing code").
  - Mehta (arXiv:2603.25764): across 1,750 SWE-bench Verified trajectories, one
    model submitted 100% of the time and resolved 44%; failing runs ended in
    silent semantic failure 68-80% of the time.
So the step is checked from the record, not trusted from the instructions.

USAGE
    python scripts/tested-after-edit.py SESSION.jsonl
    python scripts/tested-after-edit.py SESSION.jsonl --test-pattern "make check"
    python scripts/tested-after-edit.py SESSION.jsonl --json
    python scripts/tested-after-edit.py --selftest     # prove it fires, and does not

    Claude Code keeps session transcripts in ~/.claude/projects/<project>/*.jsonl
    (newest file = latest session).

    --test-pattern  extra regular expression that marks a shell command as a test
                    run (repeatable). Built in: pytest, testthat / devtools::test /
                    test_check, R CMD check, npm|yarn|pnpm test, jest, vitest,
                    go test, cargo test, mvn test, gradle test, ctest.
    --doc-ext       file extensions that are NOT code, so editing them needs no
                    re-run (default: .md .txt .rst). Repeatable; replaces the default.
    --json          machine-readable output

VERDICTS -- the same three-way shape the rest of this kit uses.
    TESTED         0   a test command ran after the last code edit, and the last
                       such run passed
    UNTESTED       1   code was edited and no test ran afterwards, OR the last test
                       run after the edit failed, OR it never returned a result
    INCONCLUSIVE   2   could not tell: the transcript is missing or unreadable, it
                       has no tool calls, or no code file was edited in it.
                       "Could not check" is never reported as a pass.

WHAT IT DOES NOT CHECK, named rather than implied.
  - It checks that tests RAN and PASSED, not that they are good tests. Pair with
    blank-and-rerun.py (do the tests bite?) and pass-to-pass.py (did a test that
    used to pass stop passing?).
  - A test command that runs only one test file counts as a test run. Read the
    command it prints.
  - Code changed through the shell (sed, echo >, a script) is not seen as an edit;
    only the Edit / Write / MultiEdit / NotebookEdit tools are.
  - "Passed" means the tool call did not report an error (non-zero exit). A test
    command that exits 0 on failure (e.g. piped through `| tail`) looks green.
  - Subagent sessions are separate transcript files; check each one.
  - It reads the Claude Code transcript format (assistant tool_use blocks, user
    tool_result blocks). Another tool's log, or a future format change, gives
    INCONCLUSIVE rather than a false pass.

Offline, standard library only, no API key, no model call. MIT-licensed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile

VERSION = "1.0.0"

VERDICT_CODE = dict([("TESTED", 0), ("UNTESTED", 1), ("INCONCLUSIVE", 2)])

EDIT_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
SHELL_TOOLS = ("Bash", "PowerShell")
DEFAULT_DOC_EXT = (".md", ".txt", ".rst")
TEST_PATTERNS = (
    r"\bpytest\b",
    r"\btestthat\b", r"devtools::test\b", r"\btest_check\b", r"\btest_dir\b",
    r"\bR\s+CMD\s+check\b", r"rcmdcheck",
    r"\b(npm|yarn|pnpm)\s+(run\s+)?test\b", r"\bjest\b", r"\bvitest\b",
    r"\bgo\s+test\b", r"\bcargo\s+test\b", r"\bmvn\b.*\btest\b", r"\bgradlew?\b.*\btest\b",
    r"\bctest\b",
)


def read_events(path: str):
    """Ordered tool calls: [{id, name, input}] and {tool_use_id: result} from a transcript."""
    calls, results = [], {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except ValueError:
                continue  # a torn last line must not hide the rest
            msg = rec.get("message") if isinstance(rec, dict) else None
            content = msg.get("content") if isinstance(msg, dict) else None
            if not isinstance(content, list):
                continue
            for block in content:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "tool_use":
                    calls.append(dict(id=block.get("id"), name=block.get("name", ""),
                                      input=block.get("input") or {}))
                elif block.get("type") == "tool_result":
                    results[block.get("tool_use_id")] = block
    return calls, results


def _result_text(result: dict) -> str:
    content = result.get("content")
    if isinstance(content, list):
        return " ".join(b.get("text", "") for b in content if isinstance(b, dict))
    return content if isinstance(content, str) else ""


def _outcome(result) -> str:
    """'passed' | 'failed' | 'no result' for one shell tool call."""
    if result is None:
        return "no result"
    if result.get("is_error"):
        return "failed"
    m = re.match(r"\s*Exit code (\d+)", _result_text(result))
    if m and m.group(1) != "0":
        return "failed"
    return "passed"


def _edited_path(call: dict) -> str:
    inp = call["input"]
    return str(inp.get("file_path") or inp.get("notebook_path") or inp.get("path") or "")


def check(path: str, extra_patterns=(), doc_ext=DEFAULT_DOC_EXT) -> dict:
    result = dict(version=VERSION, verdict="INCONCLUSIVE", reason="", transcript=path,
                  last_edit=None, test_runs_after=[], code_edits=0)
    test_re = re.compile("|".join(TEST_PATTERNS + tuple(extra_patterns)))
    try:
        calls, results = read_events(path)
    except (OSError, UnicodeDecodeError) as exc:
        result["reason"] = "transcript unreadable: %s" % exc
        return result
    if not calls:
        result["reason"] = "no tool calls found (not a Claude Code transcript, or an empty session)"
        return result
    doc_ext = tuple(e.lower() for e in doc_ext)
    last_edit_at = None
    for i, call in enumerate(calls):
        if call["name"] in EDIT_TOOLS:
            fp = _edited_path(call)
            if fp and not fp.lower().endswith(doc_ext):
                last_edit_at = i
                result["code_edits"] += 1
                result["last_edit"] = dict(index=i, tool=call["name"], file=fp)
    if last_edit_at is None:
        result["reason"] = "no code file was edited in this session, so there is nothing to check"
        return result
    for call in calls[last_edit_at + 1:]:
        if call["name"] not in SHELL_TOOLS:
            continue
        cmd = str(call["input"].get("command", ""))
        if test_re.search(cmd):
            result["test_runs_after"].append(
                dict(command=cmd, outcome=_outcome(results.get(call["id"]))))
    runs = result["test_runs_after"]
    where = "%s of %s" % (result["last_edit"]["tool"], result["last_edit"]["file"])
    if not runs:
        result["verdict"] = "UNTESTED"
        result["reason"] = "no test command ran after the last code edit (%s)" % where
    elif runs[-1]["outcome"] != "passed":
        result["verdict"] = "UNTESTED"
        result["reason"] = "the last test run after the last code edit %s: %s" % (
            "failed" if runs[-1]["outcome"] == "failed" else "returned no result",
            runs[-1]["command"])
    else:
        result["verdict"] = "TESTED"
        result["reason"] = "the last test run after the last code edit (%s) passed" % where
    return result


def report(result: dict) -> int:
    print("tested-after-edit v%s" % result["version"])
    if result["last_edit"]:
        print("  code edits in session: %d; last: %s %s" % (
            result["code_edits"], result["last_edit"]["tool"], result["last_edit"]["file"]))
    for run in result["test_runs_after"]:
        print("  %-9s %s" % (run["outcome"].upper(), run["command"]))
    print()
    print("%s: %s" % (result["verdict"], result["reason"]))
    if result["verdict"] == "UNTESTED":
        print("Run the tests now and read the result before calling the work done.")
        print("If a test is wrong, say so; never skip, delete or loosen it to get green.")
    return VERDICT_CODE[result["verdict"]]


# --------------------------------------------------------------------------
# Selftest -- BOTH DIRECTIONS, plus the inconclusive ones.
# --------------------------------------------------------------------------

def _use(i, name, **inp):
    return dict(type="assistant", message=dict(role="assistant", content=[
        dict(type="tool_use", id="t%d" % i, name=name, input=inp)]))


def _res(i, text="ok", is_error=False):
    return dict(type="user", message=dict(role="user", content=[
        dict(type="tool_result", tool_use_id="t%d" % i, content=text, is_error=is_error)]))


SELF_CASES = (
    ("tests pass after the last edit",
     [_use(1, "Edit", file_path="pool.py"), _res(1),
      _use(2, "Bash", command="python -m pytest -q"), _res(2, "3 passed")], "TESTED"),
    ("edited after the last test run",
     [_use(1, "Bash", command="python -m pytest -q"), _res(1, "3 passed"),
      _use(2, "Edit", file_path="pool.py"), _res(2)], "UNTESTED"),
    ("last test run after the edit failed",
     [_use(1, "Write", file_path="pool.R"), _res(1),
      _use(2, "Bash", command="Rscript -e 'devtools::test()'"), _res(2, "Exit code 1\nFAIL 1", True)],
     "UNTESTED"),
    ("failed, then fixed and re-run green",
     [_use(1, "Edit", file_path="pool.py"), _res(1),
      _use(2, "Bash", command="pytest"), _res(2, "Exit code 1", True),
      _use(3, "Edit", file_path="pool.py"), _res(3),
      _use(4, "Bash", command="pytest"), _res(4, "4 passed")], "TESTED"),
    ("test run never returned",
     [_use(1, "Edit", file_path="pool.py"), _res(1), _use(2, "Bash", command="pytest")], "UNTESTED"),
    ("a non-test command after the edit",
     [_use(1, "Edit", file_path="pool.py"), _res(1), _use(2, "Bash", command="git status"), _res(2)],
     "UNTESTED"),
    ("only a README edit", [_use(1, "Edit", file_path="README.md"), _res(1)], "INCONCLUSIVE"),
    ("no tool calls", [dict(type="user", message=dict(role="user", content="hello"))], "INCONCLUSIVE"),
)


def selftest() -> int:
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        for n, (label, events, want) in enumerate(SELF_CASES):
            path = os.path.join(tmp, "s%d.jsonl" % n)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("\n".join(json.dumps(e) for e in events) + "\n")
            got = check(path)["verdict"]
            if got != want:
                failures.append("%s gave %s, not %s" % (label, got, want))
        if check(os.path.join(tmp, "missing.jsonl"))["verdict"] != "INCONCLUSIVE":
            failures.append("a missing transcript was not INCONCLUSIVE")
    if failures:
        for f in failures:
            print("SELFTEST FAIL: %s" % f)
        return VERDICT_CODE["UNTESTED"]
    print("selftest OK -- a passing test run after the last edit is TESTED; no run, a")
    print("failed run, or a run with no result after the last edit is UNTESTED; no code")
    print("edit or no readable transcript is INCONCLUSIVE.")
    return VERDICT_CODE["TESTED"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Were the tests run, and green, after the agent's last code edit?",
        epilog="Verdicts: TESTED=0, UNTESTED=1, INCONCLUSIVE=2.",
    )
    ap.add_argument("transcript", nargs="?", help="Claude Code session transcript (.jsonl)")
    ap.add_argument("--test-pattern", action="append", default=[],
                    help="extra regex marking a shell command as a test run")
    ap.add_argument("--doc-ext", action="append", default=None,
                    help="extension that is not code (replaces .md .txt .rst)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true", help="prove it fires, and that it does not")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if not args.transcript:
        ap.error("give a transcript path (or --selftest)")
    try:
        result = check(args.transcript, args.test_pattern,
                       tuple(args.doc_ext) if args.doc_ext else DEFAULT_DOC_EXT)
    except re.error as exc:
        print("INCONCLUSIVE: bad --test-pattern: %s" % exc)
        return VERDICT_CODE["INCONCLUSIVE"]
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
        return VERDICT_CODE[result["verdict"]]
    return report(result)


if __name__ == "__main__":
    sys.exit(main())
