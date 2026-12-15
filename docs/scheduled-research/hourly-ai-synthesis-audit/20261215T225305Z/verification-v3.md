# Fixed-benchmark reconstruction update — 15 December 2026
HOLD. Human review pending. No new paper-level discrepancy established. The pre-existing retrospective protocol covers E29 synthetic uncertainty checks; no original prospective protocol recovered. No full benchmark rerun or AllMeta execution.

## ACTT-1: source reconciliation, negative check
FDA statistical review NDA 214787, reference ID 4671459, PDF page 26 (one-based), Table 24, https://www.fda.gov/media/144370/download . Visually inspected original table on 2026-12-15. Factual transcription only, no images redistributed.
Population: randomized ITT; all-cause mortality, FDA-labelled day 28; 10-day remdesivir vs placebo.
- Remdesivir: remained blinded 57/524; unblinded without crossover 2/17; crossover 0/0. Sum 59/541.
- Placebo: remained blinded 74/485; unblinded without crossover 0/10; crossover 3/26. Sum 77/521.
The sums match all three Figure 2 panels in the AI evaluation. The ACTT-1 publication supplement labels the same counts day 29 (https://doi.org/10.1056/NEJMoa2007764); the FDA label supports a benign timing convention or matching cut rather than an extraction discrepancy. Exact day-index convention not independently established. No correction to benchmark row.
Wang Table 3 (https://doi.org/10.1016/S0140-6736(20)31022-9) also matches 22/158 vs 10/78, day 28 ITT; retrieved indexed primary text.
## Metric implementation check (already identified; E29)
Source: https://github.com/hyesunyun/llm-meta-analysis/blob/main/evaluation/calculate_metrics.py , fetched blob 4480c256c111a63e878efa780623e762aebc4b99. Lines 80–89 compute MAE on absolute residuals; 102–111 use signed residuals for the empirical dispersion; 115–126 form a normal interval. This is a static code-level observation already recorded in the prior checkpoint. No claim that this version generated the published intervals.
Independent executable synthetic examples, population SD convention matched, nominal Wald 1.96 multiplier. These are deliberately seeded residuals, not actual model predictions. 
| Residuals | MAE | Signed SE | Absolute SE | Signed interval | Absolute interval |
|---|---:|---:|---:|---|---|
| -1,1,-1,1 | 1 | 0.5 | 0 | 0.02–1.98 | 1–1 |
| -1,2,-3,4 | 2.5 | 1.3462912 | 0.5590170 | -0.1387308–5.1387308 | 1.4043267–3.5956733 |
| 1,2,3,4 | 2.5 | 0.5590170 | 0.5590170 | 1.4043267–3.5956733 | 1.4043267–3.5956733 |
For independent sampling, a sample SD convention (ddof=1) would give 0.6454972 for the latter two absolute SE examples; clustering requires separate methods. Degenerate synthetic intervals do not imply real-world certainty. Assertions passed under Python standard library.
Existing checklist E29 explicitly covers this; no amendment. Dataset and metric output directories located, but record-level results not retrieved or adjudicated. No automated JAMA Network processing. Full gap searches, trial family reconciliation, risk of bias, certainty, benchmark score reproduction, and final interactive report remain outstanding. No outreach or release.
