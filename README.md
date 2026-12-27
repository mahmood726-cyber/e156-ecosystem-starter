# e156-ecosystem-starter

## Ahmad Meta-analysis System (AMS)

AMS is the umbrella name for the systematic review and meta-analysis workflow: PSX (Paper-based Search, Screening and Extraction) for source verification, and Ahmad Meta (formerly AllMeta) for statistical analysis. The components, protocol history, prior versions, and reviewer receipts retain their original identifiers.

**Running a systematic review?** Start with the [PSX review playbook](docs/psx-review-playbook.md) and [copyable release checklist](docs/psx-review-release-checklist.md). They cover the search-first gate, independent human checks, source-linked evidence, analysis and publication.

**[Download the latest starter kit (ZIP)](https://github.com/mahmood726-cyber/e156-ecosystem-starter/archive/refs/heads/main.zip)** — includes the harness scripts, tests and guides from `main`. Extract the ZIP, then follow the [local setup instructions](#local-install--windows--macos--linux--wsl) or the [harness setup guide](docs/HARNESS-EXECUTION.md). Downloading the source does not install dependencies.

Research automation: [durable harness setup, budgets, response recovery, portable traces, offline regression replay and isolated workers](docs/HARNESS-EXECUTION.md).

Evidence lineage: [required execution-bound derivation receipts](docs/HARNESS-DERIVATIONS.md). Next scientific comparison: [prospective study decisions and remaining inputs](docs/HARNESS-PROSPECTIVE-STUDY.md).

The [development study runner](docs/HARNESS-STUDY-RUNNER.md) connects frozen E156 and [native Pydantic](docs/HARNESS-NATIVE-PYDANTIC.md) configurations, isolated read-only execution, recovery, measured-review records and immutable ledger publication. The Pydantic path uses a custom guarded Responses bridge; live provider validation and the scientific study remain pending.

Measured execution: [native Deep Agents/Pydantic comparison, independently withheld cases and complete traces](docs/HARNESS-EXECUTION-RESULTS-2026-11-26.md). All four configurations passed the synthetic contracts; guarded E156 tied Pydantic's repetition guard. [Research sources and design choices](docs/HARNESS-RESEARCH-2026-11-26.md).
Model outputs remain unreviewed candidates; offline preparation makes no paid calls.

## Synthesis — start here (human checklist)

**For authors, clinicians, reviewers and journal editors:** [**Start with Synthesis — choose manual, optional AI or local evidence capture**](docs/SYNTHESIS-START.md). You can also [open the human checklist directly](docs/SYNTHESIS-HUMAN-CHECKLIST.md); no programming is required.

Start with **six core checks**, then use the 27 detailed questions relevant to your manuscript. Record **Pass / Review needed / Insufficient evidence / N/A with a reason**. The checklist includes a final revision sweep, a [participant-count worksheet](docs/SYNTHESIS-PARTICIPANT-WORKSHEET.md), [three worked public examples](docs/SYNTHESIS-WORKED-EXAMPLES.md) and an [optional AI prompt](docs/SYNTHESIS-COPY-PASTE-AI-PROMPT.md). A flagged inconsistency requires investigation. The current public version remains experimental.

**Real-world practical impact:** [View the documented correction and acknowledgement register](docs/SYNTHESIS-PRACTICAL-IMPACT.md), distinguishing publicly corrected records from planned corrections and confirmed errors. These selected outcomes are not an estimate of prospective accuracy.

**Need the details?** See the [methods and evidence guide](docs/SYNTHESIS-METHODS.md), [Synthesis overview](docs/SYNTHESIS-v1.3-CANDIDATE.md), [audit packet](docs/SYNTHESIS-v1.3-AUDIT-PACKET.md) and [blinded validation plan](docs/SYNTHESIS-v1.3-BLINDED-VALIDATION-PLAN.md). Independent prospective real-paper accuracy has not been established. The repository uses the [MIT licence](LICENSE); linked source papers retain their own licences. Keep manuscript evidence and correspondence private.

**Experimental source-evidence viewer (reviewer supervised):** [Inspect a published claim next to a hash-checked primary-source quotation and optional page image](docs/SYNTHESIS-SOURCE-TRIAL-PILOT.md). The offline script checks declared comparable integer counts, SD/SE labels and source-anchored unweighted count/percent arithmetic, and reuses NMA trial-identity preflight. It does not authenticate source interpretation, fit meta-analysis models, or establish scientific accuracy. Keep extracted evidence private unless rights permit sharing. The [supervised source-to-cell trial ledger](docs/SYNTHESIS-TRIAL-SOURCE-LEDGER.md) now binds individual meta-analysis extraction rows to exact trial-source tokens, with conservative overlap preflight and redacted JSON receipts; it does not fit pooled models. The [experimental published-first paired OR replay](docs/SYNTHESIS-PAIRED-OR-REPLAY.md) adds an opt-in pinned-engine bridge for a narrowly specified two-arm model; real publication-model accuracy remains unvalidated. A [documented 2026 real-publication Hartung–Knapp negative control](docs/SYNTHESIS-HK-PAPER-NEGATIVE-CONTROL.md) now exercises the actual pinned engine against a public reported trial table, while keeping original-trial verification and any scientific finding separate.

Candidate research: [reproducible SMD equation and covariance audit](reviews/smd-covariance-2026-11-17/README.md), with source pins, counterexamples and limits. Author adjudication and novelty remain open.

---

Bootstrap Mahmood's quality-dev ecosystem on a student's laptop.

This is not a single tool. It is the **install layer** that turns a fresh
Windows machine into the same environment he uses to ship E156 papers and
meta-analysis tools: agent CLIs (Claude Code / Gemini CLI / Codex) plus
curated rules, memory scaffolding, Sentinel pre-push hook, Overmind
verifier, and ProjectIndex registry.

> **New here?** After you finish the install, read [`STUDENT-WORKFLOW.md`](STUDENT-WORKFLOW.md)
> for the brainstorm→spec-lock→plan-lock→TDD→audit method, the worked-example
> repos to clone, and how the Sentinel + Overmind quality gates fit together.
> The rules give you Mahmood's enforcement; the workflow doc gives you his method.

## What you get

| Layer | Ship status | What it does |
|---|---|---|
| `rules/*.md` | v0.1.0 | Four curated rules files copied to `~/.claude/rules/`, `~/.gemini/rules/`, `~/.codex/rules/`: workflow + testing + HTML-app patterns (`rules.md`), E156 format (`e156.md`), statistics gotchas (`advanced-stats.md`), bug-prevention lessons (`lessons.md`). |
| `AGENTS.md` + `CLAUDE.md` / `GEMINI.md` / `CODEX.md` | v0.1.0 | Canonical + per-agent context files. Each agent auto-reads its own pointer; all pointers agree that `AGENTS.md` wins. |
| `memory/` scaffold | v0.1.0 | Starter `MEMORY.md` index + 4 type templates (`user` / `feedback` / `project` / `reference`). Dropped only when your memory dir is empty — never clobbers existing memory. |
| Sentinel pre-push hook | **v0.2.0** | `scripts/install-sentinel.ps1 -Repo <path>` pip-installs `sentinel` from the public repo and installs a pre-push hook with 53 rules (21 BLOCK / 28 WARN / 4 INFO; 656 tests) + skip-file marker (blocks: hardcoded paths, placeholder HMAC, silent sentinels, committed `.claude/` configs, empty-DataFrame access, stale agent-config versions, leaked secrets, MCP/JS lockfile + script integrity, baseline drift, dashboard-stat orphan, blueprint-implementation match). Bypass via `SENTINEL_BYPASS=1 git push` (logged to `~/.sentinel-logs/bypass.log`). |
| Overmind verifier | **v0.4.0** | `scripts/install-overmind.ps1` pip-installs [overmind](https://github.com/mahmood726-cyber/overmind) (pinned `v1.0.0`) from GitHub and generates a 64-hex-char `TRUTHCERT_HMAC_KEY` saved as a User env var. Run `overmind scan --repo <path>` for on-demand verification (PASS / FAIL / UNVERIFIED / REJECT). **Now includes the offline evidence-synthesis subsystem**: a deterministic meta-analysis pooling engine + `overmind gold-benchmark` (MEASURED output-correctness — reproduces published pooled estimates, e.g. metafor BCG logRR to 0.0005, fail-closed), BM25+vector hybrid retrieval, screening-recall calibration vs the 0.95 bar, claim-grounding, PRISMA flow, and reporting-bias accounting (registry linkage, ROB-ME, outcome-switching). |
| TruthCert engine | **v0.3.0** | Bundled inside Overmind (`overmind/verification/truthcert_engine.py`). HMAC-signs a certification bundle for each verified project. Requires `TRUTHCERT_HMAC_KEY` env var — installer generates and stores it. |
| ProjectIndex seed | **v0.3.0** | `scripts/install-projectindex.ps1 -Root <dir>` drops a starter `INDEX.md` (active / submission-ready / shipped / triage sections) + `reconcile_counts.py` that fails-closed when listed project paths don't exist on disk. Supply your own destination with `-Root`. |
| RCT extractor | **v0.6.0** | `scripts/install-extractor.ps1 -Target <dir>` clones [rct-extractor-v2](https://github.com/mahmood726-cyber/rct-extractor-v2) at a pinned commit and persists `RCT_EXTRACTOR_PATH` so the meta-system bridges auto-find it. Turns trial PDFs / abstract text into a [meta-starter-kit](https://github.com/mahmood726-cyber/meta-starter-kit) config — auto-detecting **all 17 disease specialties** (HIV, malaria, typhoid, schistosomiasis, sickle cell, cholera, maternal/neonatal, TB, hepatitis, meningitis, pneumonia, diarrhoeal, malnutrition, helminths, hypertension, cervical cancer, diabetes). The clone also ships the `rct_extractor` pip package + the `rct-extract` CLI (`rct-extract --specialty diabetes --input abstract.txt`, `--auto`, `--list-specialties`). The student's text→config path is **stdlib-only**; heavy PDF/scientific deps (numpy/scipy/pdfplumber, ~150 MB) are opt-in via `-WithPdfDeps`. Runs under `-Full` (core only). |
| `push-portfolio.py` | **v0.4.0** | Lightweight clone of Mahmood's `push_all_repos.py`. Scans any directory tree (configurable via `--scan-dir` / `PORTFOLIO_SCAN_DIRS` env) for git repos and either pushes existing ones or creates new GitHub repos via `gh`. Guards against the "parent repo config inheritance" gotcha (bare `.git` subdirs won't falsely inherit the home dir's remote). Flags: `--dry-run`, `--report`, `--new-only`, `--no-recursive`. |
| `long-term-plan` (optional) | separate repo | `scripts/install-long-term-plan.ps1` clones [`mahmood726-cyber/long-term-plan`](https://github.com/mahmood726-cyber/long-term-plan) (pinned to `v0.7.0`) into `~/code/long-term-plan/` and installs the only runtime dep (`pyyaml`). A weekly-refreshed, deterministic, locally-rendered project backlog with no LLM in the loop. Ships Mahmood's real backlog (43 ideas + 5 OKRs anchored to north stars) as a reference — students are expected to fork or replace `ideas.yaml` with their own. |
| `student` CLI | separate repo | Use the [reviewed source-checkout walkthrough](STUDENT-WORKFLOW.md#create-a-first-paper-from-reviewed-student-source) for its bundled CLI; the student repository is not a pip package. The separate [Windows desktop starter](https://github.com/mahmood726-cyber/e156-student-starter) has its own installer. |
| **Dashboard kit** | **source-locked** | Both RapidMeta installers read the shared component lock and verify the exact clean checkout plus deterministic generator output before persisting `RAPIDMETA_KIT_PATH`. The generator is stdlib-only; the HTML still references external resources. See the [installation contract](docs/COMPONENT-INSTALL-CONTRACT.md). |
| **AACT cockpit** | **v0.6.0** | `scripts/install-aact.ps1` clones [aact-cockpit](https://github.com/mahmood726-cyber/aact-cockpit) at a pinned commit and persists `AACT_COCKPIT_PATH`. A local DuckDB-backed cockpit for large-scale ClinicalTrials.gov/AACT analysis that emits self-auditing e156 capsules. Clone is free; **running** needs `duckdb`+`numpy` (opt-in `-WithDataDeps`/`--with-data-deps`) **and a local AACT snapshot**. Zero-setup path: read the committed `analyses/` + `templates/` examples. |
| **AACT kit** *(library)* | **source-locked** | Both installers verify the shared lock and package source before setting `AACT_KIT_PATH`. Source-only and runtime receipts are distinct. Opt-in runtime checks exercise synthetic CSV/TSV/ZIP/SQLite fixtures; PostgreSQL is unverified by this adapter. See the [AACT installation contract](docs/AACT-INSTALL-CONTRACT.md). |
| **Pairwise70 workbench** | **v0.6.0** | `scripts/install-pairwise70.ps1` clones [pairwise70-workbench](https://github.com/mahmood726-cyber/pairwise70-workbench) at a pinned commit and persists `PAIRWISE70_PATH`. An offline gallery hub that shows + reproduces every Pairwise70-family analysis; **static HTML, stats run offline in the browser, no Python deps, no tokens** — just open `index.html`. |
| **Meta self-audit + error library** | **v0.2.0** | `python scripts/meta-self-audit.py MY_REVIEW.html` runs 18 deterministic detectors over a single-file meta-analysis dashboard — **stdlib-only, offline, zero deps, no LLM**. Mined from a 626-dashboard corpus audit plus a published-literature error registry; every class is documented with a real worked example in [`docs/META-ERROR-LIBRARY.md`](docs/META-ERROR-LIBRARY.md), and [`docs/SOURCING-METHOD.md`](docs/SOURCING-METHOD.md) sets out where to source a replacement number from open data (supplements → PMC → FDA/EMA → ClinicalTrials.gov), with provenance lines and corrections recorded *beside* the original rather than over it. Fail-closed: verdicts are `CLEAN` / `DEFECTS-FOUND` / `INCONCLUSIVE` — there is deliberately **no verdict called "passed"**, and an unestablishable check exits non-zero. Optional `--metamorphic` reuses Overmind's `MetamorphicWitness` for pooling invariants. Blind spots documented alongside the detectors. |
| **Count-recovery harness** | **v1.0.0** | `python templates/count-recovery/count_recovery_harness.py --selftest` runs 14 pre-condition checks for per-arm 2×2 event-count extraction against **11 negative controls** — **stdlib-only, offline, zero deps, no LLM**. Every check exists because the mistake it catches was actually made on real data. Fail-closed: exit 1 on any BLOCK, and a BLOCKed extraction does not go downstream. Ships a runnable `example_extraction.json` + its committed report. The method it enforces is in [`COUNT_RECOVERY_PROCEDURE.md`](templates/count-recovery/COUNT_RECOVERY_PROCEDURE.md); the findings worth reading on their own — the registry adverse-events trap, and why a count that reproduces the published hazard ratio proves nothing — are in [`docs/REGISTRY-EXTRACTION-TRAPS.md`](docs/REGISTRY-EXTRACTION-TRAPS.md). |
| **Trial-identity screen** | **v1.0.0** | `python scripts/trial-identity-screen.py table.csv --universe N --i2 X` screens an included-studies table for **one trial entered more than once** — **stdlib-only, offline, zero deps, no LLM**. Arm-level and total subset-sum, near-duplicate arm matching under a transcription tolerance, transposed-column detection, and the **N-inflation + I² ≈ 0 co-signature**. Takes a CSV typed out of a published paper, so it works on reviews you did *not* write (complementing `meta-self-audit.py`'s `MEL-03`, which reads your own dashboard). Verdicts `CLEAN` / `DEFECTS-FOUND` / `INCONCLUSIVE`; oversized tables fail closed rather than returning a false all-clear. |
| **meta-harness** *(optional fetch)* | **v1.0.0** | Mahmood's reproducible meta-analysis pipeline: 32 reviews served with every step on a tab and a certificate you can replay. **Not vendored here** -- `scripts/install-meta-harness.ps1` / `.sh` downloads the [v1.0.0 release](https://github.com/mahmood726-cyber/meta-harness/releases/tag/v1.0.0) (DOI pending, v1.0.1), verifies it against the release's `SHA256SUMS` (fail-closed: mismatch, missing line, unsafe path or non-empty target all refuse) and unpacks it. Replay a review offline with `python scripts/replay_offline.py <slug>` (a git clone uses `reproduce_review.py`). Honest limits: the external audit is in progress; G1 is 13 of 22 active topics matched, and matched is not validated. Start at [`docs/meta-harness.md`](docs/meta-harness.md). |
| **E156 capsule + chart-kit** | **v0.6.0** | `scripts/install-e156-capsules.ps1` copies the **bundled** `templates/e156-capsule/` (no clone, **zero network**) and persists `E156_CAPSULES_PATH`. The E156 7-sentence capsule contract + a ~120-line **stdlib-only SVG chart-kit** (forest plot, no numpy/matplotlib) + a **pre-baked sample** capsule and chart you can read with **zero tokens**. The lowest-footprint layer in the ecosystem. |

> **The five layers above let students recreate Mahmood's meta-analysis tooling end-to-end.** Each defaults to an **offline / low-token** path and keeps heavy deps opt-in — see [`STUDENT-TOKEN-BUDGET.md`](STUDENT-TOKEN-BUDGET.md) for where tokens are (and aren't) spent.

## Quick start

### Easiest — open in your browser, full install, zero terminal

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/mahmood726-cyber/e156-ecosystem-starter?quickstart=1)

Click that badge. A free GitHub-hosted workspace opens in your browser with **the full system pre-installed**:

- Four rules files in `~/.claude/`, `~/.gemini/`, `~/.codex/`
- Memory scaffold (starter `MEMORY.md` + four templates)
- **Sentinel** pre-push hook in `~/code/my-first-repo/`
- **Overmind** verifier on PATH with a `TRUTHCERT_HMAC_KEY` generated and persisted to `~/.bashrc`
- **ProjectIndex** seed at `~/code/ProjectIndex/`
- **RCT extractor** (all 17 disease specialties) cloned to `~/code/rct-extractor-v2/` with `RCT_EXTRACTOR_PATH` set
- **Gemini CLI** + **Claude Code CLI** pre-installed (`gemini` is free; `claude` needs an Anthropic key)

No PowerShell, no terminal experience, no admin rights, no API key required for Gemini. **Build takes ~2-3 minutes** (universal image cold start + 2 npm installs + 3 pip installs from GitHub). Free tier: 60 hours/month for personal/Education GitHub accounts; remember to **stop your codespace** when done so it doesn't burn your hours. See [`.devcontainer/`](.devcontainer/) for the exact orchestration: `on-create.sh` runs `install.sh --full --github-user $GH_USER`; `on-attach.sh` prints a status report on first terminal open per session.

### Local install — Windows / macOS / Linux / WSL

Windows prerequisites: Windows 10+, PowerShell 5.1+, Git, and **Python 3.13+ on PATH for the Sentinel/full installation**. Use at least one of
[Claude Code](https://docs.anthropic.com/en/docs/claude-code),
[Gemini CLI](https://github.com/google-gemini/gemini-cli), or
[Codex](https://github.com/openai/codex) installed.

```powershell
git clone https://github.com/mahmood726-cyber/e156-ecosystem-starter
cd e156-ecosystem-starter
.\install\install.ps1               # base + interactive prompts for sub-installers (v0.6.0)
# or
.\install\install.ps1 -Full         # everything non-interactively
# or
.\install\install.ps1 -NonInteractive  # base only, skip chain prompts (CI-safe)
```

The installer will:

1. Compare its own SHA with `docs/HASH.txt` ([download-integrity check](docs/index.html#security)). This detects disagreement between the downloaded script and hash file; it cannot authenticate the publisher or detect an attacker replacing both. For a repeatable installation, review and check out an exact commit. Current starter tags are unsigned.
2. Detect which agent CLIs are on PATH and print install URLs for any missing
3. Copy `rules/*.md` into each agent's config dir (`.claude/rules/`, `.gemini/rules/`, `.codex/rules/`)
4. Drop `AGENTS.md` + `CLAUDE.md` + `GEMINI.md` + `CODEX.md` into each config dir
5. Bootstrap an empty memory scaffold in each agent's memory dir (preserves existing memory if present)
6. **Chain** (v0.6.0): Ask whether to also install Sentinel, Overmind+TruthCert, ProjectIndex, and the RCT extractor. `-Full` skips the prompts and runs all of them with defaults; `-NonInteractive` skips the chain entirely.

Flags:

- `-DryRun` — only verify the SHA gate, exit 0
- `-Force` — overwrite existing user-edited rules (default: back them up as `*.user`)
- `-Full` — chain Sentinel (`~/code/my-first-repo`) + Overmind + ProjectIndex (configured root) + RCT extractor (core only) non-interactively; install a hook separately in each later project repo
- `-NonInteractive` — skip all chain prompts (base install only)
- `-InstallSentinel <repo-path>` — chain Sentinel into a specific repo
- `-InstallOvermind` — chain Overmind + TruthCert HMAC-key setup
- `-ProjectIndexRoot <dir>` — chain ProjectIndex seed at this dir
- `-Import` — dot-source helpers only (used by Pester tests)

### Adding Sentinel to your workbook (v0.2.0)

```powershell
# From the ecosystem-starter dir, pointing at the repo you want protected:
.\scripts\install-sentinel.ps1 -Repo ..\my-paper
```

This `pip install`s the [Sentinel](https://github.com/mahmood726-cyber/Sentinel)
rule engine **pinned to the reviewed commit `5808f2bdc024506fa3d49a367c88b42b15fdf164`** and writes a
pre-push hook at `<repo>\.git\hooks\pre-push`. From then on, every `git push`
runs the scan and blocks on BLOCK findings by default. The pinned package requires Python 3.13+.

To select a reviewed upgrade or rollback, supply its full lowercase commit SHA.
Branches, tags and abbreviated SHAs are refused. This example selects the current default:

```powershell
$env:SENTINEL_REF = '5808f2bdc024506fa3d49a367c88b42b15fdf164'
.\scripts\install-sentinel.ps1 -Repo .
$env:SENTINEL_REF = $null   # restore the installer's default selection
```

Flags:
- `-Mode block` (default) — abort push on any BLOCK
- `-Mode warn` — explicit opt-in to log findings and allow push
- `-SkipPipInstall` — assume `sentinel` is already on PATH, skip pip
- `-Import` — dot-source helpers only (used by Pester tests)

To bypass a BLOCK when you're confident it's a false positive:
```powershell
$env:SENTINEL_BYPASS = '1'; git push; $env:SENTINEL_BYPASS = $null
```
Each bypass is logged to `~/.sentinel-logs/bypass.log` — the log path cannot
be redirected to `NUL`.

### Adding Overmind + TruthCert (v0.3.0)

```powershell
.\scripts\install-overmind.ps1
```

This `pip install`s [overmind](https://github.com/mahmood726-cyber/overmind)
(which bundles the TruthCert engine) **pinned to a known-good commit SHA**,
generates a 64-hex-char `TRUTHCERT_HMAC_KEY` if you don't already have one,
saves it as a User env var, and runs `overmind meta-verify` as a canary.
Override the pin via `$env:OVERMIND_REF = 'main'` (or any branch/tag/SHA).
From then on, run these commands from the repository you want to verify:

```powershell
overmind scan --repo .
overmind run-once --repo .
```

Back up the HMAC key somewhere safe — losing it invalidates all prior
signed bundles. Pass `-HmacKey <existing-key>` to the installer to reuse a
key across machines.

### Activating the research components together

With pandas and NumPy available in the selected Python environment:

```bash
python scripts/research_environment.py install --root ./research-environment
python scripts/research_environment.py verify --root ./research-environment
```

These commands work in PowerShell too. They verify RapidMeta and AACT-kit in a
separate versioned directory, then switch one active manifest. Failed candidates
leave the previous pair selected. JSON output provides the verified component
paths; existing shell bindings are not changed. Explicit rollback rechecks the
older pair before selecting it. See the [activation and recovery contract](docs/RESEARCH-ENVIRONMENT.md).

### Installing a verified dashboard generator

```powershell
.\scripts\install-rapidmeta.ps1 -Target (Join-Path $env:USERPROFILE 'code/rapidmeta-locked')
# For a disposable/session-only check, add -SessionOnly.
```

```bash
bash scripts/install-rapidmeta.sh --target "$HOME/code/rapidmeta-locked"
# For a disposable/session-only check, add --session-only.
```

The default source is an exact commit from `scripts/component-lock.json`.
`RAPIDMETA_REF` overrides must also be full lowercase commit SHAs; branches and
version tags are refused. An existing checkout must already match that commit,
origin and clean-tree contract. Use a fresh target for a different commit.
`--skip-clone` / `-SkipClone` still verifies source and runs the generator.
A failed check cannot produce a success receipt or persist a discovery path.

### Installing the AACT data-access library

```powershell
.\scripts\install-aact-kit.ps1 -Target (Join-Path $env:USERPROFILE 'code/aact-kit-locked') -SessionOnly
```

```bash
bash scripts/install-aact-kit.sh --target "$HOME/code/aact-kit-locked" --session-only
```

These commands verify source only. Add `--verify-runtime` / `-VerifyRuntime` to
check the selected Python environment and exercise four local backends without
using a real snapshot. `--with-deps` / `-WithDeps` installs the editable package
and requires those runtime checks; it now requires an active Python virtual
environment. Dependency failures refuse the install. Remove session-only mode to
persist the verified source path. See the [scope and remaining gaps](docs/AACT-INSTALL-CONTRACT.md).

### Adding a portfolio index (v0.3.0)

```powershell
$indexRoot = Join-Path $env:USERPROFILE 'code/ProjectIndex'
.\scripts\install-projectindex.ps1 -Root $indexRoot
```

Drops two files:

- `INDEX.md` — markdown template with `## Active projects` / `Submission-ready` /
  `Shipped` / `Triage` sections. Add one line per project as you start them.
- `reconcile_counts.py` — parameterised drift-detection script. Run
  `python reconcile_counts.py --root <dir>` and it exits 1 if any project
  link in `INDEX.md` points at a path that doesn't exist on disk.

Example:
```powershell
$projectIndexRoot = ".\ProjectIndex" # the directory selected with installer -Root
python (Join-Path $projectIndexRoot "reconcile_counts.py") --root $projectIndexRoot
# Reports whether the project paths you supplied resolve.
```

### Pushing your portfolio (v0.4.0)

```powershell
# One-off scan + action
$projectRoot = Join-Path $env:USERPROFILE "Projects"
python .\scripts\push-portfolio.py --scan-dir $projectRoot --github-user your-handle

# Persistent config via env vars
$env:PORTFOLIO_SCAN_DIRS = $projectRoot # separate multiple configured roots with semicolons
$env:PORTFOLIO_GITHUB_USER = "your-handle"
python .\scripts\push-portfolio.py --report      # just print status table
python .\scripts\push-portfolio.py --dry-run     # preview actions
python .\scripts\push-portfolio.py --new-only    # create + push only repos without a remote
```

For each repo found:
- If no `origin` remote → `gh repo create <user>/<name> --public --source <path> --push`
- If `origin` set → `git push origin HEAD`

Skips: `node_modules`, `venv`, `.venv`, `__pycache__`, `build`, `dist`,
`site-packages`, `.pytest_cache`, `.mypy_cache`.

### Auditing your own meta-analysis (v0.2.0)

```bash
python scripts/meta-self-audit.py MY_REVIEW.html            # human-readable
python scripts/meta-self-audit.py MY_REVIEW.html --json     # for CI or an agent

# optional: also check your pooling code against invariants any correct
# implementation must satisfy (reuses Overmind's MetamorphicWitness)
python scripts/meta-self-audit.py MY_REVIEW.html \
    --metamorphic templates/meta-self-audit/pooling_probe.py
```

Eighteen deterministic detectors over one self-contained HTML report. **Offline,
standard library only, no API key, no model call**, about a second on a weak
laptop. Each class is documented with a real worked example in
[`docs/META-ERROR-LIBRARY.md`](docs/META-ERROR-LIBRARY.md):

| | Detectors |
|---|---|
| **Critical** | continuous outcome pooled as a ratio · effect measure vs data type · the same trial counted twice (subset-sum on denominators) · point estimate outside its own interval · impossible value on the ratio scale · false-green badge · headline vs prespecified estimate · forest-plot labels reversed or permuted against their values |
| **High** | Egger/funnel/trim-fill/meta-regression below k=10 (and the `k >= 3` gate bug itself) · PRISMA arithmetic that doesn't reconcile · "FI=0 means robust" · missing harms synthesis · studies outside the stated search window · malformed or self-contradictory registry identifiers |
| **Medium** | template contamination and placeholder leaks · commit timestamp claimed as PROSPERO registration · unjustified date floor / placebo-only comparator filter · stale search sold as current |

When a detector sends you back for a better number,
[`docs/SOURCING-METHOD.md`](docs/SOURCING-METHOD.md) is the open-data route to
it — and the rule that a correction goes *beside* the original, never over it.

Verdicts are `CLEAN` (exit 0), `DEFECTS-FOUND` (exit 1) and `INCONCLUSIVE`
(exit 2). There is deliberately **no verdict called "passed"**: a detector that
cannot establish the facts it needs returns `INCONCLUSIVE` and exits non-zero,
because "I could not check this" silently becoming "this is fine" is itself one
of the catalogued error classes. A crashed detector is inconclusive, never clean.

**Read the blind spots before you trust a `CLEAN`.** They are listed next to the
detectors in the library — the checks are text-pattern matching over one
rendered page, they cannot see your extraction sheet or your actual search, and
nothing here recomputes your pooled estimate from raw data.

Wire it into a pre-push hook alongside Sentinel if you want it enforced:

```bash
python scripts/meta-self-audit.py MY_REVIEW.html || exit 1
```

### Recovering per-arm event counts (v1.0.0)

To pool a trial yourself instead of inheriting somebody else's pooled number, you
need per-arm 2×2 counts. This is the machinery for getting them safely.

```bash
python templates/count-recovery/count_recovery_harness.py --selftest   # 14 checks, 11 negative controls
python templates/count-recovery/count_recovery_harness.py --chain      # retrieval fallback order
python templates/count-recovery/count_recovery_harness.py example_extraction.json
```

Standard library only, offline, no API key, no model call. Exit code 1 means at least
one BLOCK, and a BLOCKed extraction does not go downstream.

Four rules sit under the fourteen checks: **read the number, never compute it**; **a
blocked fetch is a blocked fetch, never an absence**; **identifiers by lookup, never
recall**; **fail closed**.

Two findings on [`docs/REGISTRY-EXTRACTION-TRAPS.md`](docs/REGISTRY-EXTRACTION-TRAPS.md)
are worth reading even if you never run the tool:

- ClinicalTrials.gov's **adverse-events module posts an integer death count even when
  the efficacy outcomes are percentage-only**, which makes it look like a universal
  key. Across six trials it was identical twice, and out by more than 2× once.
- The obvious defence — check your counts against the published hazard ratio — **does
  not work**. For ODYSSEY OUTCOMES the adverse-events pair (RR 0.856) and the efficacy
  pair (RR 0.852) both reproduce the published 0.85 while differing by ~100 events per
  arm. **Agreement authenticates nothing; only disagreement is informative.**

### Screening a review for a trial counted twice (v1.0.0)

```bash
python scripts/trial-identity-screen.py --selftest
python scripts/trial-identity-screen.py templates/trial-identity/finerenone_table1_example.csv \
    --universe 22000 --i2 0
```

Of six published syntheses adjudicated in this programme, **three were erroneous, and
all three were the same species**: one trial counted as several, or characterised as
something it is not. The root cause is matching on the **citation string** rather than
on **trial identity**. It leaves a computable signature — participant total inflated
well past the number ever randomised, together with **I² ≈ 0**, which is what pooling
data against itself produces.

The screen takes a CSV you can type out of a published paper, so it works on reviews
you did not write. It reconciles arms as well as totals, matches near-duplicates under
a transcription tolerance, and catches transposed arm columns. **Low heterogeneity on
its own is not flagged** — consistent trials produce it legitimately; it is the
co-occurrence that is diagnostic. Every hit is a prompt to check the registry
identifier, not a verdict.

### Offline agent helpers — don't pay tokens for what you already have

Three stdlib-only, offline, no-LLM scripts under `scripts/` cut the single
biggest token cost on a capped plan: asking an agent to *regenerate* or
*re-derive* something the ecosystem already ships. They read local files, never
the network, and each supports `--json` (or structured) output so an agent can
consume them programmatically as well as a human at a terminal.

| Script | Answers | One-liner |
|---|---|---|
| `reuse.py` | "What reusable function/class already exists for X?" | `python scripts/reuse.py find "forest plot"` |
| `recall.py` | "Which of my saved memories are relevant to X?" (Okapi BM25 over the memory dir) | `python scripts/recall.py "sentinel hook"` |
| `find-related-repos.py` | "Have I built anything like X before?" (ranks the ProjectIndex portfolio) | `python scripts/find-related-repos.py "sglt2 hfpef"` |

```powershell
# Before asking an agent to write a chart/loader/helper — copy, don't regenerate:
python scripts\reuse.py find "funnel plot" --plain
python scripts\reuse.py find "aact loader" --json      # machine-readable

# Retrieve relevant memories instead of loading the whole flat index:
python scripts\recall.py "ed25519 signing" -k 3
python scripts\recall.py "overmind nightly" --json     # machine-readable
python scripts\recall.py --health                      # is the flat index still cheap?

# Portfolio recon before starting a new project:
python scripts\find-related-repos.py "fragility index meta-analysis" --top 8
python scripts\find-related-repos.py "transportability" --names-only
```

`reuse.py` searches a pre-baked, committed index (`scripts/reuse-index.json`);
run `python scripts/reuse.py build` once if you install a kit into a
non-default location. `recall.py` discovers only the Claude Code memory store
whose encoded project path matches the current working directory **and** whose
operator-verified origin matches the canonical project identity. Encoded names
can collide (`trial-a` versus `trial/a`), so unbound stores are refused. After
checking that a store belongs exclusively to the project, run
`python scripts/recall.py --memory-dir <store> --bind-project <project>` once.
This records ownership; it cannot detect previously mixed content. The command
never overwrites an existing binding. Moved projects require explicit review.
From another directory, pass `--memory-dir` or `$CLAUDE_MEMORY_DIR` explicitly; it never falls
back to another project's sole or newest store. An unreadable Markdown entry,
invalid UTF-8, or link outside the store refuses the query with exit 2. JSON hits
carry `sha256` and `evidence_status: unverified_memory`: identity is not source
verification. The store remains offline, with deterministic BM25 ranking.

The [research harness roadmap](docs/RESEARCH-HARNESS-ROADMAP.md) covers memory,
component installation, source-to-claim provenance, review workflows and held-out
evaluation. [Benchmark evidence](benchmark.md) separates executed development
controls from external documented capabilities and unmeasured scientific accuracy.
The [Synthesis checklist workflow](docs/SYNTHESIS-HARNESS-PILOT.md) brings the six
core checks, 27 detailed checks and revision sweep into source-replayed review
records. It preserves human judgments, evidence attachments, corrections and
declared check time; automatic checks never fill human Pass statuses. The same
guide specifies the supervised pilot and independent unseen-cohort evaluation.
The [source replay contract](docs/SYNTHESIS-REPLAY.md) adds offline reconstruction
of source-bound Synthesis participant checks and typed report-to-trial links,
with exact archived inputs and an external manifest digest. Licensed real-paper
development examples are included. Registration links preserve the registry's
reference type and leave cohort overlap and outcome equivalence unassessed;
replay agreement does not establish scientific validity.
An optional [RO-Crate export](docs/SYNTHESIS-ROCRATE.md) packages the verified
bytes and software with a new execution record. Profile validation and scientific
validity remain separate from byte integrity.
`find-related-repos.py` reads the ProjectIndex manifest or `INDEX.md` (see
["Adding a portfolio index"](#adding-a-portfolio-index-v030) above) and exits
`2` with guidance if no index exists yet. See
[`STUDENT-TOKEN-BUDGET.md`](STUDENT-TOKEN-BUDGET.md) for where these fit in the
token-budget playbook.

### Adding a long-term-plan (optional)

```powershell
.\scripts\install-long-term-plan.ps1
.\scripts\install-long-term-plan.ps1 -Root (Join-Path $env:USERPROFILE "code\long-term-plan") -Ref v0.7.0
```

Clones [`mahmood726-cyber/long-term-plan`](https://github.com/mahmood726-cyber/long-term-plan)
**pinned to a tagged release** (`v0.7.0` by default) into `~/code/long-term-plan/`
and installs the only runtime dep (`pyyaml`).

The published clone ships Mahmood's real backlog (43 ideas + 5 OKR-style
quarterly objectives anchored to north stars) as a reference. The expectation
is that you **fork or replace** the content with your own — edit
`ideas.yaml` / `objectives.yaml` / `north_star_tags.yaml` to point at your
work, then run the weekly reranker:

```powershell
cd ~\code\long-term-plan
python scripts\weekly_plan_update.py             # rerank + render
python scripts\weekly_plan_update.py --pick <id> # flip an idea to in-progress
python scripts\weekly_plan_update.py --add "..."  # append a new idea
```

Override the pin via `$env:LONG_TERM_PLAN_REF = 'main'` (or any branch/tag/SHA)
to opt into bleeding-edge.

Flags:
- `-Root <dir>` — target dir (default: `~\code\long-term-plan`)
- `-Ref <tag>` — git ref to check out (default: `v0.7.0`)
- `-Force` — re-run on an existing clone (otherwise idempotent)
- `-Import` — dot-source helpers only (used by Pester tests)

## Agent test integrity (opt-in, v1.0.0)

Two small checks for when an AI agent writes or fixes code that has tests. Neither is switched on by the installer.

- `scripts/protect-test-config.py`: a Claude Code hook that blocks the agent from editing test setup/config (`conftest.py`, `pytest.ini`, `tox.ini`, coverage and JS test config, R testthat setup) and tells it to report the problem instead.
- `scripts/blank-and-rerun.py`: blanks a function in a throwaway copy and re-runs your tests. If they still pass, they do not test it, and a "matches R" claim resting on them fails.

Plain-language guide and install snippet: [docs/AGENT-TEST-INTEGRITY.md](docs/AGENT-TEST-INTEGRITY.md).

## Run what CI runs, locally (opt-in, v1.0.0)

`python scripts/verify-local.py` runs every CI check that can run on your machine (pytest, bash suites, HASH check, i18n parity, Pester, ShellCheck, PSScriptAnalyzer, lychee), one named limb per CI step. A missing tool is `COULD-NOT-EXECUTE` (exit 2), never a silent skip; excuse it by name with `--allow-missing <limb>` and it prints as `NOT RUN`. Opt in to running it before every commit with `git config core.hooksPath .githooks`. A test fails CI if a CI step has no matching limb. Guide: [docs/VERIFY-LOCAL.md](docs/VERIFY-LOCAL.md).

## Staying current

The ecosystem moves. Two updaters keep a fresh install and the starter itself in
sync — one for users, one for the maintainer.

### Users — pull the latest published starter

```powershell
.\scripts\update-ecosystem.ps1            # download latest main, re-run install (memory preserved)
.\scripts\update-ecosystem.ps1 -Full      # also re-chain Sentinel / Overmind / ProjectIndex
.\scripts\update-ecosystem.ps1 -Ref v0.7.0   # pin to a tagged release instead of main
```

This downloads the current starter, re-copies rules/context (backing up any local
edits as `*.user`), and **never clobbers your memory**. It's the `scoop update`
of the ecosystem.

### Maintainer — refresh the install-layer pins from source

Each layer installs its source repo at a pinned 40-hex commit. When you push new
work to `rct-extractor-v2`, `Sentinel`, `overmind`, `rapidmeta-kit`,
`pairwise70-workbench`, `aact-cockpit`, or `aact-kit`, run the **author-side
updater** so the starter ships your latest:

```bash
python scripts/refresh-ecosystem-pins.py            # dry-run: report drift
python scripts/refresh-ecosystem-pins.py --check    # CI: exit 1 if any pin is stale
python scripts/refresh-ecosystem-pins.py --apply             # rewrite stale pins (.sh + .ps1 + README)
python scripts/refresh-ecosystem-pins.py --apply --layer extractor   # one layer
python scripts/refresh-ecosystem-pins.py --apply --commit --push     # bump, commit, ff-only push
```

For eligible development SHA pins, it queries the repo's latest pushed commit
(`git ls-remote … HEAD`), rewrites the pin in both installers and the README
short-SHA, and is **idempotent**
(no-op when current), **non-destructive** (review-then-commit; ff-only push), and
**pins-only** — it never touches memory, secrets, or rules. Tag-pinned layers
(e.g. `long-term-plan`) are left alone. Sentinel and Overmind remain frozen;
RapidMeta and AACT-kit consume `scripts/component-lock.json` and requires a reviewed manual
lock change. Errors return nonzero and prevent automatic commit/push; an error
can leave earlier development-pin edits for inspection. After it runs, if you also hand-edited
`install/install.{ps1,sh}`, run `bash scripts/regen-hashes.sh`.

**Memory + private settings** sync through a *separate, private* channel —
[`claude-ecosystem-sync`](https://github.com/mahmood726-cyber/claude-ecosystem-sync)
(`ecosync.ps1`) — by design, so nothing personal lands in this public starter.

**Automate it (optional).** Re-pin weekly via a scheduled task:

```powershell
$action  = New-ScheduledTaskAction -Execute 'python' `
  -Argument 'scripts\refresh-ecosystem-pins.py --apply --commit --push' `
  -WorkingDirectory (Resolve-Path .).Path
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At 7am
Register-ScheduledTask -TaskName 'e156-starter-pin-refresh' -Action $action -Trigger $trigger
```

## Design principles (from `AGENTS.md`)

1. **OA-only.** No paid data sources.
2. **No secrets.** Credentials go in env vars or gitignored files, never committed.
3. **Memory != evidence.** Verify current state before quoting memory.
4. **Fail-closed.** Any unclear state is an error, not a silent default.
5. **Determinism.** Same input, same output; pinned seeds for stochastic methods.

See [`AGENTS.md`](AGENTS.md) for the full rules.

## What's in each rules file

- [`rules/rules.md`](rules/rules.md) — workflow, testing, HTML-app patterns (consolidated 2026-04-15)
- [`rules/e156.md`](rules/e156.md) — 7-sentence paper contract, workbook protection, deploy pipeline
- [`rules/advanced-stats.md`](rules/advanced-stats.md) — statistical gotchas (pooling, heterogeneity, NMA, DTA, Bayesian, survival)
- [`rules/lessons.md`](rules/lessons.md) — accumulated mistake-prevention rules from past sessions

## Adapting to your own setup

The installed rules use configured E156, ProjectIndex, Sentinel and Overmind
roots, plus GitHub user `mahmood726-cyber`. You can either:

1. Use the installer defaults, or
2. Substitute your own paths and update the rules files after install
   (your edits are preserved when you re-run `install.ps1` — your version
   is backed up as `<name>.md.user`)

## Other languages

Abridged landing pages are available in:

- 🇫🇷 [Français](https://mahmood726-cyber.github.io/e156-ecosystem-starter/fr/)
- 🇵🇹 [Português](https://mahmood726-cyber.github.io/e156-ecosystem-starter/pt/)
- 🇸🇦 [العربية](https://mahmood726-cyber.github.io/e156-ecosystem-starter/ar/) (RTL)

These cover the install command, verify step, and prereqs — the full English
page remains canonical for everything else (security model, troubleshooting,
example projects, design principles). Install commands themselves are
identical across all four languages.

## Privacy: install transcripts auto-redact secrets

The installer writes a transcript log of every run (so you can attach it to
a GitHub issue if something breaks). On exit, the log is automatically
scrubbed for API keys, tokens, and high-entropy secrets that may have been
pasted, echoed, or otherwise captured during the run:

- Google AI Studio keys (`AIza…`) → `[REDACTED-google-api-key]`
- OpenAI / Anthropic keys (`sk-…` / `sk-ant-…`) → `[REDACTED-openai-key]` / `[REDACTED-anthropic-key]`
- GitHub tokens (`ghp_/gho_/ghs_/ghu_…`) → `[REDACTED-github-token]`
- AWS access keys (`AKIA…`) → `[REDACTED-aws-access-key]`
- 64-hex strings (TruthCert HMAC, generic crypto) → `[REDACTED-64hex]`
- JWTs (`eyJ…token…`) → `[REDACTED-jwt]`
- `setx` / `export` of `*_KEY` / `*_TOKEN` / `*_SECRET` / `*_PASS` / `*_HMAC` env vars → value redacted

Redaction runs in-place after `Stop-Transcript` (PowerShell) or via an
`EXIT` trap (bash), so even partial / failed installs get a sanitised log.
Tests cover all eight pattern families on both shells.

## CI

The main [test workflow](.github/workflows/test.yml) covers:

- **Pester (Windows):** PowerShell test suites covering
  install helpers, redaction, supply-chain pinning, SHA gate, doctor report,
  hook-backup, second-rerun rules-backup, Sentinel/Overmind/ProjectIndex/update wrappers.
- **Bash (Ubuntu):** shell tests covering install.sh helpers, redaction,
  pinning, dot-source hygiene, rollback, template rendering, hook-backup,
  second-rerun rules-backup.
- **Lint:** ShellCheck (severity `error`) on all `.sh` files +
  PSScriptAnalyzer (severity `error`) on all `.ps1` files.
- **Python:** the collected regression suite and enforcement contracts.
- **Additional gates:** Windows capsule unpacking, bootstrap SHA checks,
  Sentinel rule-list drift, and Pages link checks. Separate workflows cover
  replay, source audit, adjudication, signatures, and reviewer authorization;
  component/full-install workflows have their own triggers. Workflow files and
  exact-commit Actions results are authoritative for current coverage.

The intent is that any regression in install path, secret-redaction, or
supply-chain pinning fails CI before reaching a student.

## License

MIT. Rules files are released as curated working-process documentation.
Use, adapt, fork freely.

## Companion repos

- [`e156-student-starter`](https://github.com/mahmood726-cyber/e156-student-starter) — narrow submission-pipeline CLI (`student new`, `student validate`, `student publish`, etc.)
- [`e156-binary-mirror`](https://github.com/mahmood726-cyber/e156-binary-mirror) — content-stable mirror of large pinned binaries

### Replay signature trust

The optional [signing adapter](docs/SYNTHESIS-SIGNING.md) binds an existing replay
to a separately approved project/key policy, using Overmind Ed25519 signing.
Verification checks the signature and re-executes the replay. Scientific validity,
human review and freshness remain unestablished; no production keys are enrolled.

### Persistent audit recovery

The [review runner](docs/SYNTHESIS-REVIEW-RUNNER.md) persists one source-replay
audit with an externally anchored protocol. Each advance rechecks evidence and
code, changed dependencies invalidate the run, and retries return one stable local
receipt. SQLite transactions support process restart and writer exclusion.
Completion retains HOLD; search and screening remain future stages.

### Source-bound decision records

The [decision-record adapter](docs/SYNTHESIS-ADJUDICATION.md) binds cohort and
outcome scopes to exact archived source passages, preserves two declared reviewer
ballots and a separate adjudication, and revalidates all evidence on every read.
Incomplete scope and disagreements remain explicit. Reviewer identity and semantic
support are unverified; even agreement retains pooling HOLD. The example has no
invented reviewer decisions.

The optional [reviewer authorization stage](docs/SYNTHESIS-REVIEWER-AUTH.md) binds
every recorded decision to an approved signing key and an externally anchored
reviewer roster. Its SQLite workflow rechecks signatures, policies, evidence and
code on every resume; changed dependencies invalidate completion. Keys are
authenticated under the supplied policy; real-world reviewer identity,
independence and scientific correctness remain unestablished. Completion retains HOLD.
