# Five-review reuse map · 17 December 2026

The source code and README review found useful existing components. Reuse each within its demonstrated scope, rather than creating another parallel tool or transferring any validation claim between topics.

| Existing component | Apply to these reviews | Boundary |
| --- | --- | --- |
| Synthesis Search | Independently replay or lint every frozen PubMed string, inspect known-study failures and PubMed term translation; preserve source-specific receipt and broad/priority queues. | Held-out translation missed some strategies. It does not validate completeness or substitute for an information specialist. |
| Synthesis Screener | Keep separate review × PMID screening identifiers and exact prior outputs across the five queues; use family-aware re-review and discrepancy tracking. | Earlier scores were corrected after a PMID-only join bug; configured recall/workload bar was not demonstrated. No exclusion threshold adopted. |
| HF Living Atlas | Reuse independent export + version fingerprint, waiting/disagreement handling, and append-only amendment discipline. | The linked HF calibration fell short as registered; do not silently rewrite a decision rule after seeing data. This is not the HF study, and no human comparison is recorded here. |
| Existing source-check viewer pattern | Paired source/candidate with source locator, explicit missingness, timestamped receipts and named person; lock independent source-only checks separately. | A number match says nothing by itself about cohort, endpoint or time. Do not publish private crops, source files or reviewer exports. |
| ClinicalTrials.gov v2 extractor | Clinical study routes now grounded in a live smoke test across the five trial examples. Use an explicit endpoint route and arm IDs. | No posted results is not no events. Same titles can refer to different units. A registry HR is not recomputed from two event counts. |
| Synthesis source-to-cell ledger | Bind each field to the frozen source hash, locator, study family, arm, outcome and timepoint. Keep authentic receipt private where rights require, publish only cleared lineage. | A matching hash is not source interpretation, trial identity or appraisal; keep disagreements on hold rather than treating them as discrepancies or errors. |
| AllMeta study-bus contract | Export only verified, estimand-compatible batches; keep a separate traceable manifest linking each effect to exact source, CI quantile, study family and confirmation. Validate against native reference code before any model claim. | The bus carries log effect and log-SE but not all clinical context. Do not merge arbitrary normal/rare-event or hazard/risk scales, unverified rows, wrong CI levels, or pooled duplicates. No active transfer made. |
| Protocol/version practice | Preserve dates and nature of pre-existing analyses and outcomes access; freeze new amendments before affected decisions. | A timestamp is reproducibility evidence, not a retrospective claim of prospective registration. |

## Verified technical check, not human sign-off

All 15 upstream offline extractor tests passed. The exact extractor blob is in the [smoke receipt](psx-registry-source-smoke-0900.json). Registry snapshots were retrieved directly from the official API. For COAPT, two 24-month outcomes have the **same registry title**. One row is 160/283 recurrent events; the other is 92/151 people with an event, denominators 302/312. The extractor rejected the event-total row as a participant table. For FIGARO-DKD, both observed first-event counts and the separately reported time-to-event HR were preserved. At the check ODIn-AF, TB-PRACTECAL and EFFORT landmark records had no posted results; use their publications rather than imputing zeros. This does not claim any wider registry validation.

## Entry points

- [Synthesis Search](https://github.com/mahmood726-cyber/synthesis-search) and [Synthesis Screener](https://github.com/mahmood726-cyber/synthesis-screener)
- [HF Atlas reconciliation](https://github.com/mahmood726-cyber/hf-living-atlas/blob/main/scripts/reconcile_check.py) and [Synthesis source ledger](https://github.com/mahmood726-cyber/e156-ecosystem-starter/blob/main/docs/SYNTHESIS-TRIAL-SOURCE-LEDGER.md)
- [AllMeta data contract](https://github.com/mahmood726-cyber/allmeta/blob/main/shared/ma-studies-v1.md)
- [First 15 AI-assisted candidate screening proposals](psx-ai-screening-ledger-v01.json)

These are development notes and receipts, not an approved review protocol, RAISE certification or manuscript readiness decision.
