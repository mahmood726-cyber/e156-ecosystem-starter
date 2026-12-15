# Research recovered from scheduled run summaries

These are partial records from 15 December 2026. The original packages were unavailable at the time of recovery. Values are transcribed from working notes and require independent review. No human sign-off or clinical recommendation is implied.

## African evidence review

[RTS,S/AS01E safety review](https://doi.org/10.1371/journal.pgph.0004387). The pilot linked nine of eleven reports to four trial identifiers. Bejon 2008, Lusingu 2010 and Olotu 2011 share NCT00380393. Partnership 2011 and 2014, Mendoza 2019 and Otieno 2020 share NCT00866619. Check individual outcomes and participant overlap before inferring double counting. The [NCT03281291 record](https://clinicaltrials.gov/study/NCT03281291?tab=results) points to parent trial NCT03276962 for safety data. Keep unmeasured outcomes separate from zero events.

## AI extraction

[Yun et al.](https://proceedings.mlr.press/v252/yun24a.html) and [their code](https://github.com/hyesunyun/llm-meta-analysis). The four-trial remdesivir reconstruction yielded the following forest plot estimates. Agreement of pooled results cannot establish the accuracy of individual fields.

| Series | Estimate | Lower | Upper |
|---|---:|---:|---:|
| Reference | 0.919458 | 0.789422 | 1.070914 |
| GPT-4 | 0.924026 | 0.795619 | 1.073157 |
| Mistral | 0.924284 | 0.795538 | 1.073865 |

## Medical AI

[Stutz et al.](https://doi.org/10.1016/j.media.2025.103556). Exploratory top-three accuracy under alternative tie weights, in percent.

| Model | Released implementation | Manuscript equation |
|---|---:|---:|
| A | 72.57319 | 72.36775 |
| B | 72.41911 | 72.57319 |
| C | 69.38880 | 69.49153 |
| D | 68.05342 | 67.79661 |

The pilot identified changes in the leading reference diagnosis for 83 of 1,947 cases. Reconcile the manuscript count of 1,939 with the released arrays before interpreting rankings.

## Regulatory reconstruction

[ADHERE](https://doi.org/10.1016/S1474-4422%2824%2900309-0), NICE ID6409. Stage A working extraction follows.

| Population | Responders | Response | Exact 95% CI |
|---|---:|---:|---:|
| Overall | 214/322 | 66.5% | 61.0–71.6% |
| Prespecified sensitivity | 214/304 | 70.4% | 64.9–75.5% |
| Previous corticosteroids | 49/63 | 77.8% | 65.5–87.3% |
| Previous immunoglobulins | 97/165 | 58.8% | 50.9–66.4% |
| Off treatment | 68/94 | 72.3% | 62.2–81.1% |

Stage B observed relapses were 31/111 and 59/110. Retain the distinction between crude proportions and time-to-event estimates.

## Lancet reconstruction

[LATA](https://doi.org/10.1016/S0140-6736%2826%2901537-0). Confirmed viral rebound by week 96 was recorded for 2/235 and 15/241 participants. The crude difference of −5.37 percentage points and adjusted estimate of −5.5 use different methods.

## Gulf reconstruction

[Vericiguat review](https://doi.org/10.24911/amem.15-3231). The later v0.3 note flags a question about recurrent admissions. Check whether each numerator counts people or admissions before interpreting a binary risk ratio. The archived [v0.2 files](gulf/) precede that work.

## UKLFI evidence review

The February 2025 review, page 32, paragraph 124, and FEWS NET dated 31 May 2024 both give a lower confidence limit of 28.86% for a 29.25% malnutrition estimate. The IPC publication dated 18 March 2024 gives 26.86%. Recheck the originating calculation. The review reproduced its immediate source.
