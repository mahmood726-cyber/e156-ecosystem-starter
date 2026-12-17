# RESHAPE-HF2: additional outcomes and who holds the original data

**17 December 2026 • Outcome-expansion addendum.** This is the same randomized study (NCT02444338), not a new cohort. No author outreach, data release, or independent human verification has occurred.

## Best original-data route

- **University Medical Center Göttingen (UMG):** legal sponsor and coordinating trial unit. The [investigators’ trial design paper](https://academic.oup.com/eurjhf/article/26/4/984/8328882) and [trial contact page](https://reshapehf2.org/contact/) confirm that route. The original protocol identifies the UMG Trial Unit as responsible for data management and the UMG medical statistics team led by Tim Friede as responsible for statistical analysis. [Stefan Anker is the main report's corresponding author](https://www.nejm.org/doi/full/10.1056/NEJMoa2314328).
- **Javed Butler and the secondary-analysis investigators:** the [European Heart Journal paper’s “Data Availability” section](https://academic.oup.com/eurheartj/article/47/19/2290/8384163) explicitly says de-identified study data are available on request. That is a documented investigator route, not confirmation of open download or that the secondary-analysis files contain TIMI data. For missing harms, recommend going first to UMG or Anker for an aggregate table; no patient-level transfer is needed for that.
- **Abbott** funded the trial, but was not its legal sponsor. Its [general investigator-sponsored research policy](https://www.cardiovascular.abbott/us/en/hcp/investigator-sponsored-studies/hf-iss.html) is not evidence of what Abbott currently holds for this individual trial. **French HAS** has a [published assessment](https://www.has-sante.fr/upload/docs/evamed/CNEDIMTS-8053_MITRACLIP_G5_06%20janvier%202026_8053_avis.pdf#page=11), not a public patient dataset; its observational bleeds are not RESHAPE randomized counts.
- **Other reviewers** do have derivative data. [Ammirabile et al.](https://pubmed.ncbi.nlm.nih.gov/41549691/) reconstructed individual time-to-event records; that is not original adjudication data. [Paulino-González et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13532097/) explicitly report using previously published studies and lacking access for an original IPD meta-analysis. Exact title/NCT searches did not verify public raw files in an external sharing catalogue. This is not proof that none exists.

## Added results: Kansas City Cardiomyopathy Questionnaire clinical summary score (KCCQ-CSS)

[Butler et al., Results/Methods and Figure 5](https://academic.oup.com/eurheartj/article/47/19/2290/8384163). These are trial-author secondary analyses of the same 505 participants. Selected responder odds ratios as reported:

| Response | Month 1 OR (95% CI) | Month 6 OR (95% CI) |
|---|---|---|
| Improvement ≥5 points | 3.13 (2.06–4.78) | 3.38 (2.09–5.45) |
| Improvement ≥10 points | 4.05 (2.52–6.50) | 3.12 (1.93–5.02) |
| Improvement ≥15 points | 4.75 (2.86–7.87) | 3.25 (1.94–5.45) |
| Deterioration ≥5 points | 0.33 (0.21–0.54) | 0.34 (0.19–0.57) |

Score availability: **481/505 (95.2%), 421/505 (83.4%), 362/505 (71.6%), 304/505 (60.2%)** at months 1, 6, 12 and 24. These fractions are overall score availability against original enrollment, **not** arm-specific analyzable denominators or counts of dropout. Death prior to follow-up was categorized as not improving or deteriorating depending on analysis; other missing scores were not imputed and ceiling rules affected achievable response. Premature terminations **13/250 vs 41/255** comprise loss to follow-up **4 vs 15**, withdrawal **8 vs 18**, other **1 vs 8**; these patients were censored. Keep for missing-data appraisal, not evidence of a treatment effect on retention. Don't infer all missing scores were caused by premature terminations.

## Added trial strata: Table 3 clinical outcomes

The two counts are **events / person-years** (person-years are rounded in the published subgroup table). Do not interpret them as participants/randomized or calculate raw risks. Three rows per outcome overlap with the main trial and may not be counted as independent trial estimates.

| Outcome | Follow-up | Baseline CSS | Device events / PY | Control events / PY | Published effect (95% CI) |
|---|---|---|---|---|---|
| CV death + total HF admissions | 24 months | <38.9 | 66 / 129 | 92 / 116 | .71 [.48–1.05] |
| CV death + total HF admissions | 24 months | 38.9–66.1 | 45 / 141 | 82 / 128 | .50 [.29–.85] |
| CV death + total HF admissions | 24 months | >66.1 | 40 / 137 | 51 / 134 | .73 [.38–1.41] |
| Total HF admissions | 24 months | <38.9 | 47 / 130 | 69 / 117 | .68 [.43–1.05] |
| Total HF admissions | 24 months | 38.9–66.1 | 33 / 142 | 68 / 129 | .44 [.24–.81] |
| Total HF admissions | 24 months | >66.1 | 30 / 137 | 41 / 135 | .70 [.34–1.45] |
| Total admissions, any cause | 24 months | <38.9 | 82 / 130 | 92 / 117 | .89 [.62–1.28] |
| Total admissions, any cause | 24 months | 38.9–66.1 | 62 / 142 | 85 / 129 | .66 [.41–1.07] |
| Total admissions, any cause | 24 months | >66.1 | 55 / 137 | 56 / 135 | .97 [.55–1.70] |
| All-cause death | Complete follow-up; not fixed 24 months | <38.9 | 52 / 262 | 54 / 233 | .83 [.57–1.22] |
| All-cause death | Complete follow-up; not fixed 24 months | 38.9–66.1 | 47 / 293 | 46 / 260 | .92 [.61–1.38] |
| All-cause death | Complete follow-up; not fixed 24 months | >66.1 | 43 / 281 | 42 / 268 | .93 [.61–1.43] |

Arithmetic check of events: composite 151/225, recurrent HF admissions 110/178, recurrent all-cause admissions 199/233, all-cause death 142/142. All agree with [original trial Table 2](https://www.nejm.org/doi/full/10.1056/NEJMoa2314328). Retain the last three rows as **complete follow-up**: the secondary paper’s prose calls these 24-month mortality estimates, but the Table 3 heading and 142/142 counts match the main paper’s longer follow-up; its true fixed 24-month count is 51/67. Also keep the recurrent composite as a **rate ratio** (Table 3, Methods and Results), not the HR label in the abstract or first-event curves in Figure 1. Interaction p=.53 for this recurrent composite and p=.48 for recurrent HF admissions; no evidence that the middle tertile benefits more merely because its within-tertile CI excludes 1.

Second source-check flag, not an automatic correction: [Butler Results](https://academic.oup.com/eurheartj/article/47/19/2290/8384163) calls 138.2 mL a median LV end-diastolic volume, yet its Table 2 subgroup medians are 190.0/214.5/199.0 mL and the original trial reports an overall median around 205 mL. The 138.2 value is closer to Table 2’s end-systolic medians. Treat it as a likely label or population discrepancy, not a confirmed end-systolic median. Use the primary report for the documented overall baseline LVEDV.

## What would close the remaining gap

Priority table for UMG: **unique randomized participants with at least one TIMI major bleed**, randomized totals and safety-evaluable totals, observation start and cutoffs (30 days, 12 months and 24 months if available), total bleeds separately, adjudication/version, unobserved follow-up and crossover handling. Request matching new renal replacement therapy results and the final safety definitions/analysis plan only as secondary requests. A narrow aggregate table is preferable to full patient-level access. If authorized later, next tier is the final protocol and SAP, cause-specific endpoint counts, counts at risk and censoring conventions; never publish restricted data without authorization.

Publisher supplement locators: [hospitalization paper, Supplemental Table 6](https://www.sciencedirect.com/science/article/pii/S0735109724082330) for crossover sensitivity; [EHJ paper, Supplementary Tables S1–S6](https://academic.oup.com/eurheartj/article/47/19/2290/8384163) for scores and missingness. The separate attachments were not verified on this pass. No public source checked in this pass established arm-by-arm TIMI major bleeding.
