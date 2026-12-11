# Every number in your report should be in a saved output (opt-in, v1.0.0, added 2026-12-11)

**Who this is for.** Anyone who writes up results produced by code, by
themselves or with an AI agent (Claude Code, Codex, Gemini). You do not need to
be a software engineer to use it.

**The problem in one sentence.** A number can reach a report without ever
having been produced by the analysis: a typo, a value from an earlier run, a
number the agent remembered, or one made up to fit.

The kit already asks that *every number carries a provenance line*
(`STUDENT-WORKFLOW.md`). This script checks the mechanical half of that rule:
for every number in the report, is there a saved output file that contains it?

| Source | What it found |
|---|---|
| Kassis, [arXiv:2612.15554](https://arxiv.org/abs/2612.15554) | Pre-registered study, 384 AI-agent sessions on 8 biomedical analysis tasks. Without help, 22% of the numbers in agents' reports could be traced to a saved output. With a workflow that required it, 86-91%. (Planted-bait behaviour did not clearly change, so this improves checkability, not honesty.) |
| Gao, [arXiv:2611.22835](https://arxiv.org/abs/2611.22835) | All delivered labels were correct, yet 16 responses misreported facts: passing checks are not the same as a true write-up. |
| Yu et al., [arXiv:2608.26753](https://arxiv.org/abs/2608.26753) | Agents silently shrank datasets or swapped methods; an audit anchored to saved references caught it. |

## What it does

`scripts/trace-numbers.py` reads your report and the files your analysis
wrote (CSV, JSON, TXT, R output, logs, or a folder of them). Each number in the
report must appear in at least one of those files **at the precision the report
shows**:

- report `0.73`, output `0.7312` -> traced (rounds to 0.73)
- report `47.3%`, output `0.4731` -> traced (a proportion counts)
- report `12,758`, output `12758` -> traced
- report `0.78`, output only `0.7312` -> **UNTRACED**
- report `0.29`, output only `-0.2876` -> **UNTRACED** (the sign matters)

Results:

- every checked number found -> `TRACED` (exit 0)
- any number found nowhere -> `UNTRACED` (exit 1), listed with its line
- no readable output file, or no number to check -> `INCONCLUSIVE` (exit 2),
  never a pass

## Run it

```bash
python scripts/trace-numbers.py paper.md --outputs results/
python scripts/trace-numbers.py paper.md --outputs results/ --outputs data/trials.csv
python scripts/trace-numbers.py paper.md --outputs results/ --show-sources   # where each was found
```

If the report quotes your input data (for example the number of patients in a
trial), add the input file with another `--outputs`.

Check it works (offline): `python scripts/trace-numbers.py --selftest`

**If a number is UNTRACED:** find where it came from. If the analysis never
saved it, change the code so that it does and re-run. If it is wrong, fix the
report. **Do not type the number into an output file by hand**; that defeats the
check. A number that genuinely needs no trace (a random seed, a protocol
constant) can be passed with `--ignore-value 4242`, or the line can carry
`<!-- no-trace -->`.

## What it skips on purpose

Whole numbers below 10, years, dates and times, web links, identifiers
(NCT numbers, arXiv/DOI/PMID, version numbers), numbers after Table / Figure /
Section, thresholds after `<` or `>` (as in `p < 0.001`), the 95 in "95% CI",
numbered headings and list items, citation brackets like `[12]`, and fenced code
blocks. The skipped count is printed so you can see it.

## Limits

- It finds **a** match, not **the** match. A wrong number that happens to round
  to some unrelated output value passes. Coarse numbers (0.5, 12) are the most
  at risk. Use `--show-sources` and look.
- It trusts the files it is given. Keep outputs written by code, not by hand.
- Numbers in words ("twelve"), fractions, powers of ten (1.2 x 10^-4), images
  and PDFs are not read.
- It does not check that a number is *right*. Known-answer tests against R and
  `blank-and-rerun.py` do that job.
- Nothing runs it unless you do.

---

*Standard library only, offline, no API key, no model call. Added from the
2026-12-11 entry of the research log in the meta-harness repo,
`docs/ai-coding-research-log.md`.*
