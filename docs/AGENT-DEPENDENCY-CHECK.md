# Check new packages before you install them (opt-in, v1.0.0, added 2026-12-10)

**Who this is for.** Anyone who lets an AI coding agent (Claude Code, Codex,
Gemini) add packages to a Python or R project. You do not need to be a software
engineer to use it.

**The problem in one sentence.** AI models sometimes invent package names that
sound right, and attackers register those invented names so that the next
person who installs them gets malware.

This is measured, not hypothetical:

| Source | What it found |
|---|---|
| Churilov, [arXiv:2605.17062](https://arxiv.org/abs/2605.17062) | 5 models, about 200,000 prompts: 4.6-6.1% of suggested packages did not exist. 127 invented names were made up by all five models, and 53 of them were still free for anyone to register. |
| Wang et al., [arXiv:2610.09264](https://arxiv.org/abs/2610.09264) | A poisoned, community-shared agent rule file can make a coding agent swap a real dependency for an attacker's package. |
| Liu et al., [arXiv:2605.09594](https://arxiv.org/abs/2605.09594) | The same can be done through a malicious agent *Skill*, and the evaluated Skill scanners struggled to catch it. |

Because the agent's own judgment is what gets fooled, the check runs outside
the agent and asks the public registry directly.

## What it does

`scripts/check-new-deps.py` looks at the packages that were **added** to
`requirements*.txt`, `requirements*.in`, `pyproject.toml` (Python, checked on
PyPI) or an R `DESCRIPTION` file (checked on CRAN). For each new name it asks:

- **Does it exist?** If not: `MISSING`. The model probably invented it.
- **Has anything ever been published under it?** If not: `NO-RELEASES`.
- **Is it older than 30 days?** If not: `TOO-NEW`. Someone may have
  registered it recently to catch exactly this mistake.

Results:

- Everything fine, or no new packages -> `CLEAN` (exit 0).
- Any name flagged -> `DEFECTS-FOUND` (exit 1). **Do not install it.**
- Could not reach the registry, unknown git branch, unreadable file ->
  `INCONCLUSIVE` (exit 2), never a pass.

## Run it

After an agent's change, before `pip install -r ...` or `install.packages()`:

```bash
python scripts/check-new-deps.py diff                 # compares with origin/main
python scripts/check-new-deps.py diff --base main --root path/to/your/project
```

Before installing a package an agent told you about:

```bash
python scripts/check-new-deps.py names some-package other-package
python scripts/check-new-deps.py names --ecosystem cran metafor
```

Check it works (offline): `python scripts/check-new-deps.py --selftest`

**If a name is flagged** but you have checked it yourself (an internal package,
or a Bioconductor package, which is not on CRAN), re-run with
`--allow that-name`. Otherwise, ask the agent what the package is for and find
the real one.

## Limits

- It does not judge whether an old, real package is safe or the one you meant:
  a misspelling of a popular package that someone registered years ago passes.
  Read the names.
- A package installed straight from the shell (`pip install x`) without being
  written into a dependency file is not seen by `diff`; use `names` first.
- URL, path and git requirements are listed as "not checked".
- No lock files, transitive dependencies, conda, npm or Bioconductor.
- It needs the internet, and nothing runs it unless you do.

---

*Standard library only, no API key, no model call. Added from the 2026-12-10
entry of the research log in the meta-harness repo,
`docs/ai-coding-research-log.md` (deferred from the 2026-10-22 entry).*
