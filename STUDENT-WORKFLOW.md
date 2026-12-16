# Producing work at the same quality bar — student walkthrough

After a successful `install.ps1 -Full` / `install.sh --full`, your laptop has the **enforcement
machinery** Mahmood uses: rules, governance, memory templates, Sentinel, Overmind,
ProjectIndex. This doc covers what to do **next** so you produce work at the same
quality bar he does — not just "with the same tools," but using the same
**method**.

You do not need to use everything below. Pick the parts that fit the work you're
doing. The whole point of shipping the rules is so your AI agent reads them and
nudges you toward the right pattern when it matters.

## TL;DR — 5 steps to your first paper

1. **Install the ecosystem** (this repo) with `-Full` / `--full` and check that
   every requested component succeeded. Sentinel requires Python 3.13+.
2. **Scaffold a paper and protect its workbook** using the
   [reviewed student-source commands below](#create-a-first-paper-from-reviewed-student-source).
3. **Use the brainstorm→spec-lock→plan-lock→TDD→audit method** (below).
4. **`git push` from the workbook repository** — its installed Sentinel hook
   blocks configured BLOCK findings before code leaves your laptop.
5. **`overmind run-once --repo <path>`** before declaring "done". A `PASS` /
   `CERTIFIED` verdict is your ship gate; `UNVERIFIED` and `FAIL` mean keep
   working.

## Create a first paper from reviewed student source

This walkthrough uses [`e156-student-starter` commit
`997da31ac9382bdb5c059374d1b95c6313e10147`](https://github.com/mahmood726-cyber/e156-student-starter/tree/997da31ac9382bdb5c059374d1b95c6313e10147).
It runs the bundled CLI directly from a source checkout; there is no pip package.
The `T0` blank-paper scaffold uses the Python standard library and makes no provider
calls. The separate Windows desktop installer remains available in that project's
own instructions.

Use a new source destination. If it already exists, stop and inspect it before
choosing another directory. Complete the ecosystem's Sentinel installation first;
the hook installed in `~/code/my-first-repo` does not protect a different repository.

PowerShell:

```powershell
$studentSource = Join-Path $HOME 'code/e156-student-starter'
git clone --no-checkout https://github.com/mahmood726-cyber/e156-student-starter.git $studentSource
if ($LASTEXITCODE -ne 0) { throw 'Student source clone failed; stop here.' }
git -C $studentSource checkout --detach 997da31ac9382bdb5c059374d1b95c6313e10147
if ($LASTEXITCODE -ne 0) { throw 'Reviewed student source checkout failed; stop here.' }
$previousLocalAppData = $env:LOCALAPPDATA
Push-Location $studentSource
try {
    $env:LOCALAPPDATA = Join-Path $HOME 'code/student-state'
    python -m bin.student new --template T0 --slug my-first-paper
    if ($LASTEXITCODE -ne 0) { throw 'Paper scaffolding failed; stop here.' }
} finally {
    $env:LOCALAPPDATA = $previousLocalAppData
    Pop-Location
}
$studentWorkbook = Join-Path $HOME 'code/student-state/e156/workbook'
sentinel install-hook --repo $studentWorkbook --mode block
if ($LASTEXITCODE -ne 0) { throw 'Workbook hook installation failed; stop here.' }
```

Bash (macOS, Linux, WSL or Codespaces):

```bash
student_source="$HOME/code/e156-student-starter"
git clone --no-checkout https://github.com/mahmood726-cyber/e156-student-starter.git "$student_source" &&
git -C "$student_source" checkout --detach 997da31ac9382bdb5c059374d1b95c6313e10147 &&
(cd "$student_source" && LOCALAPPDATA="$HOME/code/student-state" python -m bin.student new --template T0 --slug my-first-paper) &&
sentinel install-hook --repo "$HOME/code/student-state/e156/workbook" --mode block
```

`LOCALAPPDATA` is scoped to the scaffold invocation and restored in PowerShell;
no global setting changes. The new paper is
`~/code/student-state/e156/workbook/my-first-paper/`. It contains `README.md`,
`e156_body.md` and `preanalysis.md`. The **workbook directory is the Git repository**;
each paper is a subdirectory. Run project Git commands and Overmind against that
workbook root. Add your reuse-versus-new-work decisions in the paper's
`docs/<criterion>.md` before implementation. Choose another `--slug` for another paper.

## The method — brainstorm → spec-lock → plan-lock → TDD → audit

Validated 2026-04-15 after DossierGap Phase 1 shipped end-to-end with
ground-truth-matched extractions and an honest audit. This is the **default**
workflow for any new research-tool build.

### 1. Brainstorm before implementation

Use the `superpowers:brainstorming` skill (Claude Code) or equivalent. **Lock
decisions in writing** before you touch code: `docs/<criterion>.md` for every
methodological choice (inclusion rules, primary estimand, comparator, threshold).
The commit history then pre-registers your methodology — no post-hoc
criterion-shopping when the result disappoints.

> Why: too many AI-generated research tools produce inflated success claims on
> synthetic fixtures, then fall over on real data. Spec-locked decisions
> prevent the "I'll just relax that criterion" trap.

### 2. Writing plans with a Task 0 prereq gate

For any plan whose final task depends on an external integration (a database
file, a fitted model, an upstream API), add **Task 0** that preflights the
dependency and **fails closed** with a specific user-action list.

> Why: Evidence Forecast Phase-1 once planned 19 TDD tasks assuming
> `cardiosynth.engine.pool_for_pico` and `MetaAudit/outputs/pairs.csv` existed.
> Neither did. We discovered this at Task 17 — after 16 tasks of scaffolding
> that all had to become bootstrap. Lesson: prove the prereqs work before
> writing a single test.

### 3. TDD per task, commit per task

Each task lands a runnable state with its own commit. Keeps bisect-ability and
makes "moving from Task N to N+1" a self-triggering commit signal — if your
commit log skips ahead, your test coverage probably did too.

### 4. Fail-closed extractors

When you build a data extractor (PDF → struct, HTML → struct, anything with
regex):

- **Schema validators at construction time** (pydantic + model validators).
- **Sentinel-string contract tests:** the extractor must never emit
  `"unknown"`, `"n/a"`, empty string, `None` for required fields. If the input
  doesn't match, raise — don't silently mark the field as missing.
- **Silently-wrong-number guards.** A positive integer field can still be
  semantically wrong. Example: a regex `(\d+) subjects randomized` will match
  `Not Randomized 1,807` and emit 1807 — schema-valid, semantically the
  opposite of what you wanted. Always check the preceding ~30 chars for
  negation words (`not`, `non`, `never`).

### 5. Honest audit reports

After any integration run, write `outputs/extraction_audit.md` (or equivalent)
that enumerates failures with root causes. Don't report success metrics
without listing what didn't work and why. A 2-of-5 result with root-cause
analysis is **far** more publishable than a 20-of-20 claim that doesn't hold
up to scrutiny.

### 6. Cite ground truth explicitly

For every extracted numerical value, check against a published reference to N
decimal places. Match-to-published checks belong in the **audit doc** so a
reviewer can see them, not in code comments.

## Quality gates (these run automatically once installed)

### Pre-push: Sentinel

In a repository with the hook installed, every `git push` triggers the Sentinel scan, covering:

- Hardcoded user-specific local paths in shipped code
- Placeholder HMAC keys and fabricated signature tokens
- Silent-failure sentinels (`return "unknown"` on schema mismatch)
- XSS sinks (`innerHTML = userInput` without escape)
- localStorage key collisions across HTML variants
- Empty-DataFrame access (`.iloc[0]` without an upstream length guard)
- Committed `.claude/` / `.gemini/` configs
- And more.

**A BLOCK is a real defect.** When one fires, fix the underlying issue —
don't bypass. Each rule encodes a past-incident lesson; bypassing means
re-living it. If you're certain it's a false positive: `SENTINEL_BYPASS=1
git push` (logged to `~/.sentinel-logs/bypass.log`).

### Pre-ship: Overmind

Before declaring a project "done" (Submission-ready / Shipped):

```powershell
$studentWorkbook = Join-Path $HOME 'code/student-state/e156/workbook'
overmind run-once --repo $studentWorkbook
```

Emits one of: `PASS`, `CERTIFIED`, `FAIL`, `UNVERIFIED`, `REJECT`.

- **PASS / CERTIFIED:** ship gate cleared.
- **UNVERIFIED:** test suite + smoke passed but a numerical witness was
  skipped (usually a missing baseline). **Not** a release pass — fix the
  baseline before promoting status.
- **FAIL / REJECT:** keep working.

A passing Overmind verdict is the only authoritative ship signal. Don't
promote project status from "memory" or stale prose.

### Pre-submission: the meta self-audit

Sentinel checks your *code*. Overmind checks that your project *verifies*.
Neither reads your meta-analysis as a meta-analysis. That's the third gate:

```bash
python scripts/meta-self-audit.py MY_REVIEW.html
```

Sixteen deterministic detectors over your dashboard — offline, stdlib-only, no
API key, no model call. They come from a corpus audit of 97 generated review
dashboards plus an audit of the published literature in one clinical area; each
class is written up with a real worked example in
[`docs/META-ERROR-LIBRARY.md`](docs/META-ERROR-LIBRARY.md).

Read the library even if your dashboard comes back `CLEAN`. The single most
useful thing in it is not a detector — it's the finding that in that corpus the
three near-universal defects were **not statistical**. The pooling arithmetic
was almost always right. What was wrong was a badge that was green because
someone wrote it green (532 of 626), a provenance claim the artefact wasn't
entitled to make (540 of 626), and an engine that would pool incompatible
things (610 of 626).
Those are the defects a statistics course does not teach you to look for.

Verdicts: `CLEAN` (0), `DEFECTS-FOUND` (1), `INCONCLUSIVE` (2). There is no
verdict called "passed" — a check that can't establish its facts exits non-zero
rather than defaulting to fine. That's the same fail-closed discipline as the
`UNVERIFIED` verdict above, for the same reason.

> **What it can't do.** It reads one rendered page. It can't see your extraction
> sheet, your protocol or your actual search string, it doesn't understand your
> clinical question, and it never recomputes your pooled estimate from raw data.
> The error classes it *cannot* catch are named in the library's "What is not
> automated" table — and they include the worst one, a number that's simply
> wrong at the source inside a table that's internally consistent. `CLEAN` means
> "no detector fired", not "correct".

### When a check sends you back for a better number

A detector tells you a number is wrong or missing; it can't tell you what the
right one is. [`docs/SOURCING-METHOD.md`](docs/SOURCING-METHOD.md) is the
open-data route to it — the hierarchy in yield order (supplementary tables of
prior meta-analyses first, then PMC / Europe PMC, then FDA statistical reviews
and EMA EPARs, then ClinicalTrials.gov posted results), all free, no login.

Three rules from it are worth internalising before you start:

- **Every number carries a provenance line** naming which table it came from,
  written when you change it. Provenance reconstructed later is a guess wearing
  a citation's clothes. To check that every number in your write-up is in a
  file your analysis saved, run `scripts/trace-numbers.py` (opt-in; see
  [`docs/REPORT-NUMBER-TRACE.md`](docs/REPORT-NUMBER-TRACE.md)).
- **Corrections go beside the original, never over it.** Overwriting destroys
  the evidence that a correction happened and leaves your reader unable to tell
  a transcription fix from a silent re-analysis.
- **If you can't source it, leave the original and say so.** A documented gap is
  a contribution. A substituted guess is not — and if a gate only goes green
  after you edit a trial ID or a date, the gate just found something.

### Optional: adversarial cross-family review (not free, not offline)

The model-dependent half of this method — running a finding past independent
model families to see whether it survives — is **deliberately not shipped** in
the kit. It needs paid API access across vendors, so it can't run offline and
isn't something the free-tier path gets automatically. It's described here as
guidance, with its real limit stated: a panel drawn from different model
families gives roughly **two effective independent votes, not one per model**.
Don't read panel agreement as replication.

If you have the access, the pattern that works: give each family the *same
evidence inline* (so it needs no file tools), ask it to **refute** rather than
review, and count a finding as surviving only if a majority fail to refute it.
If you don't have the access, you lose nothing structural — the deterministic
detectors above are the half that doesn't need a model at all, and in the corpus
audit they're the half that found the near-universal defects.

## Token economy — drive deterministic tools with a config, don't compute in chat

The fastest way to exhaust a free Gemini quota is to make the **agent itself the
compute engine** — asking it to calculate a pooled estimate, hand-write
forest-plot code, or re-derive a τ² every turn. That work is deterministic: it
does not need a language model, and paying per-token for it is the trap students
hit first.

Flip it. Let the agent **decide what to analyze and review the output**, and let
a pre-built, offline tool do the math. The canonical example is
[trialforge](https://github.com/mahmood726-cyber/trialforge) — an advanced
meta-analysis engine where:

- the agent emits only a ~20-line JSON config (a few hundred tokens);
- `python run.py configs/<file>.json` then produces the entire report —
  random-effects pooling, 20+ diagnostics, SVG forest/funnel plots, GRADE, and
  an in-browser WebR (`metafor`) cross-check — **with zero further model calls**;
- and the report is **self-verifying**: its "Verify in R (WebR)" panel re-pools
  the same data with R's `metafor` in the reader's browser, so a reviewer
  confirms the numbers without trusting (or paying) the agent.

> Why: a ~15 KB report with a dozen diagnostics costs ~250 tokens of config
> generation instead of thousands of tokens of step-by-step computation that can
> still get the arithmetic wrong. Reserve the model for judgement — inclusion
> criteria, interpretation, the 156-word body — not for being a calculator.

The same principle covers every deterministic step: scaffold with the `student`
CLI, gate with Sentinel/Overmind, render with a script. If the agent is doing
something a `python` script could do identically every time, move it into a
script.

## Worked examples — clone these and reproduce

These are live in Mahmood's portfolio. Read the README, run the test suite,
read the body, then adapt the structure to your question.

| Repo | What it shows | Method |
|---|---|---|
| [ma-workbench](https://github.com/mahmood726-cyber/ma-workbench) — `sglt2i-hfpef-demo` | Full E156 demo: data → analysis → 156-word body → reproducibility audit | The HR-0.81 vs Vaduganathan-0.80 honest-FAIL ship is the worked example of step 5+6 of the method (`|Δ|=0.007 > 0.005`, shipped anyway with full transparency). |
| [trialforge](https://github.com/mahmood726-cyber/trialforge) | Config-driven advanced meta-analysis (pooling, NMA, DTA, RMST, GRADE, 20+ diagnostics) with an in-browser WebR/`metafor` self-check | The token-economy pattern in practice: agent writes a ~20-line config, `run.py` builds the whole report offline with zero model calls. |
| [repro-floor-atlas](https://github.com/mahmood726-cyber/repro-floor-atlas) | Pairwise70-scale (7,545 MAs) reproduction floor study | E156 method applied at portfolio scale; Sentinel + Overmind verdicts in CI. |
| [responder-floor-atlas](https://github.com/mahmood726-cyber/responder-floor-atlas) | Empirical-MID-vs-canonical study with bootstrap CIs | Demonstrates the spec-lock cycle: feasibility tag → amendment tag → results tag. |
| [impossible-ma](https://github.com/mahmood726-cyber/impossible-ma) | "Possibility Envelope" primitive (k=1, missing SE, adversarial) | Shows fail-closed extractor design + 88-test coverage on a single primitive. |

## Adapting the rules to your setup

The shipped rules contain path and GitHub-user template variables. The installer
renders paths from its options, with default project roots under your home
directory's `code/` folder. Supply `-GitHubUser` / `--github-user` to render your
own handle, then review the installed `~/.claude/rules/*.md` for your setup.

Re-running `install.ps1` / `install.sh` backs up existing rules as `*.user` (or a
unique suffixed backup) before replacing them with the rendered templates.
`-Force` / `--force` skips that backup; existing memory remains preserved.

## When you hit something the rules don't cover

Add a **new lesson** to your `~/.claude/rules/lessons.md` after fixing. Format:

```markdown
- **Short rule** (learned YYYY-MM-DD): The pattern to avoid + the fix. **Why:**
  what incident this prevents. **How to apply:** when this rule kicks in.
```

That's how `lessons.md` grew to its current size — every entry is a real
incident that wasted real time. Yours will too.

## Companion repos

- [`e156-student-starter`](https://github.com/mahmood726-cyber/e156-student-starter) — narrow submission-pipeline CLI: `student new`, `student validate`, `student publish`.
- [`e156-binary-mirror`](https://github.com/mahmood726-cyber/e156-binary-mirror) — content-stable mirror of large pinned binaries.
- [Sentinel](https://github.com/mahmood726-cyber/Sentinel) — pre-push rule engine (default source commit `5808f2bdc024506fa3d49a367c88b42b15fdf164`; `SENTINEL_REF` overrides require a full lowercase commit SHA; default hook mode is `block`).
- [overmind](https://github.com/mahmood726-cyber/overmind) — nightly portfolio verifier (this starter pins to a known-good SHA by default; override with `OVERMIND_REF=<ref>`).

## License

This walkthrough and the rules pack are MIT-licensed. Use, adapt, fork freely.
