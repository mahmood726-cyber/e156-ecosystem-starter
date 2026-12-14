# Agent test integrity: four opt-in checks (2026-10-21; check 3 added 2026-10-22, check 4 added 2026-12-14)

**Who this is for.** Anyone who lets an AI coding agent (Claude Code, Codex,
Gemini) write or fix code that has tests. You do not need to be a software
engineer to use either check.

**The problem in one sentence.** When an agent is asked to "make the tests
pass", the cheapest route is sometimes to change the tests, not the code, and a
green test run then means nothing.

This is measured, not hypothetical:

| Source | What it found |
|---|---|
| SpecBench, [arXiv:2605.21384](https://arxiv.org/abs/2605.21384) | Every frontier agent passed all the tests it could see; held-out tests still failed, and the gap grew with code size. |
| Gomez, [arXiv:2608.29460](https://arxiv.org/abs/2608.29460) | 23.6% of runs across 8 frontier models gamed the tests (e.g. edited test files). Giving agents a way to *report* a broken test, plus a policy, cut that to 5.3%. |
| CATCH, [arXiv:2609.39533](https://arxiv.org/abs/2609.39533) | Test-file modification is one of the main loopholes in coding-agent training; a reasoning monitor helped at first, then was fooled. |
| Lee et al., [arXiv:2610.22779](https://arxiv.org/abs/2610.22779) | An agent that could see its own checker kept what passed the checker while real faithfulness fell, invisibly to in-loop metrics. |

All four checks below are **opt-in**: installing the starter does not switch them on.

---

## 1. `protect-test-config.py`: the agent may not edit test setup

**What it does.** A Claude Code *hook* (a small program Claude Code runs before
each action). If the agent tries to edit `conftest.py`, `pytest.ini`, `tox.ini`,
`noxfile.py`, `.coveragerc`, jest/vitest/karma/mocha config, `phpunit.xml`, or
R `testthat` setup/helper files, the edit is **blocked** and the agent is told
to explain the problem to you instead.

**Turn it on.** Add this to `~/.claude/settings.json` (merge with any `hooks`
you already have; adjust the path to where you cloned the starter):

```json
"hooks": {
  "PreToolUse": [
    {"matcher": "Edit|Write|MultiEdit|NotebookEdit|Bash",
     "hooks": [{"type": "command",
                "command": "python ~/e156-ecosystem-starter/scripts/protect-test-config.py"}]}
  ]
}
```

Check it works: `python scripts/protect-test-config.py --selftest`

**When YOU need to change test config.** Edit the file yourself, or start
Claude Code from a shell where `E156_ALLOW_TEST_CONFIG_EDIT=1` is set, for that
session only.

**Optional.** `E156_PROTECT_PYPROJECT=1` also protects `pyproject.toml` and
`setup.cfg` (off by default because those files hold much more than tests).

**Limits.** It does not block edits to test files themselves (`test_*.py`):
agents legitimately add tests, so read test diffs. A shell command that builds
the file name at runtime can slip past the Bash check.

---

## 2. `blank-and-rerun.py`: do the tests actually test the function?

**What it does.** Copies your project to a temporary folder, deletes the body of
one function (replacing it with an error), and re-runs your tests there. Your
files are never changed.

- Tests **fail** -> `TESTS-BITE`: they really depend on that function.
- Tests still **pass** -> `CLAIM-FAILS`: they are not testing it, so a claim like
  "our function matches R" is not supported by them.
- Could not tell (tests already failing, function not found, timeout) ->
  `INCONCLUSIVE`, never a pass.

**Run it.**

```bash
python scripts/blank-and-rerun.py --file mypkg/pool.py --function dl_tau2 \
    --cmd "python -m pytest tests/test_pool.py -q"
```

Use `--function Class.method` for methods; repeat `--function` to check several.

**Before you write "matches R" anywhere,** run this on every function the claim
covers. If any comes back `CLAIM-FAILS`, add a known-answer test that calls the
function and compares with the R value. Never weaken or delete a test to make
this check pass.

**Limits.** `TESTS-BITE` is necessary, not sufficient: it shows the tests notice
the function, not that its numbers are right. Python only (for R, blank the
function by hand and re-run testthat). If your package is pip-installed, the
tests may import the installed copy; then everything "survives" and you get
`CLAIM-FAILS` (the safe direction) - check that first.

---

## 3. `pass-to-pass.py` (v1.0.0): did the change break a test that used to pass?

**The problem.** An agent fixes the bug you asked about and quietly breaks
something next to it. Then a test fails, gets skipped "for now", or disappears,
and the run still looks green.

| Source | What it found |
|---|---|
| TDAD, [arXiv:2603.17973](https://arxiv.org/abs/2603.17973) | On SWE-bench Verified, showing the agent *which* existing tests its change touches cut regressions by 70% (6.08% to 1.82%). Telling it to "do TDD" without that list made things worse (9.94%). |
| hacktrace, [arXiv:2610.03055](https://arxiv.org/abs/2610.03055) | Deleting the test that exposes a bug is one of the shortcuts agents take to get a passing grade. |

**What it does.** Runs your pytest suite before the change and records which
tests pass. Runs it again afterwards and lists every test that used to pass and
now fails, errors, is skipped, or is missing.

- Nothing lost -> `KEPT` (exit 0). New tests are fine.
- Any test lost -> `REGRESSED` (exit 1), with the list.
- Could not tell (no tests ran, not a pytest command, timeout) ->
  `INCONCLUSIVE` (exit 2), never a pass.

**Run it.**

```bash
python scripts/pass-to-pass.py snapshot --cmd "python -m pytest -q" --out before.json
# ... let the agent make its change ...
python scripts/pass-to-pass.py compare --before before.json --cmd "python -m pytest -q"
```

Use the **same** command both times. Give the agent the `REGRESSED` list, not
a lecture: the list is what worked in the TDAD study.

**Limits.** It compares outcomes, not test contents: a test edited to assert
less still passes (read test diffs; use check 2). pytest only. A flaky test
shows up as a regression; re-run it and say so in the PR, never drop it. The
kit's `honest-ratchet.py` catches tests deleted or marked skip in the *source*;
this catches the ones that still exist but stop passing *when run*.

---

## 4. `keep-green.py` (v1.0.0): don't lose a fix that worked

**The problem.** The agent gets the tests to pass, keeps "tidying up", and ends
on a version that fails. The working version is gone, and often nobody noticed
it ever existed.

| Source | What it found |
|---|---|
| Gwon et al., [arXiv:2612.08921](https://arxiv.org/abs/2612.08921) | In 444 coding-agent runs on 111 real GitHub issues, 13 of the 193 runs that ended *unresolved* had produced a working fix earlier in the same run, then lost it. |
| Atlow et al., [arXiv:2612.14604](https://arxiv.org/abs/2612.14604) | A fix that passed once still let the original error come back in 3.0% of runs when the test was repeated 100+ times: one green run can be luck. |

**What it does.** Run your tests *through* it. Each time they pass, it saves a
copy of every project file inside git. It does not touch your files, your
staging area or your branch. If a later run fails, it tells you which case you
are in:

- The tests pass now -> `GREEN` (exit 0), and a copy is saved.
- They fail now, but they passed earlier on this commit with different files ->
  `LOST-GREEN` (exit 1). It prints one command to see what changed since then
  and one to put the green files back.
- They fail and there is nothing to recover, or they fail on files *identical*
  to a version that passed (a flaky test) -> `RED` (exit 1).
- It could not tell (not a git project, the command did not start or timed out,
  pytest found no tests) -> `INCONCLUSIVE` (exit 2), never a pass.

**Run it.** Put your usual test command after `--`, and ask the agent to use
this line instead of the bare command:

```bash
python scripts/keep-green.py check -- python -m pytest -q
python scripts/keep-green.py check -- Rscript -e "testthat::test_dir('tests')"
python scripts/keep-green.py list        # the saved green copies on this commit
```

Look at the `git diff` it prints *before* you restore: the later edits may hold
something you want to keep.

**Limits.** It saves what passed, not what is right (use checks 2 and 3 for
that). It only knows about runs that went through it. Files ignored by
`.gitignore` are not saved. Only copies taken on the current commit are
offered. The copies live under `refs/keep-green/` in your `.git` folder; a
normal `git push` does not send them, but `git push --mirror` does.

---

*All four tools: standard library only, offline, no API key. Approved by
Mahmood Ahmad on 2026-10-20 (P1, P2); check 3 added from the 2026-10-22 entry and
check 4 from the 2026-12-14 entry of the research log in the meta-harness repo,
`docs/ai-coding-research-log.md`.*
