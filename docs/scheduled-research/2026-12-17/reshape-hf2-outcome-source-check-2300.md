# RESHAPE-HF2: 24-month source and analysis check

**17 December 2026 • Working extraction; zero independent human sign-offs.** Units below are deliberately separated. This does not add another randomized trial or change the pooled result.

## Arm sizes: confirmed source conflict; do not import the JACC headers

[Anker et al., NEJM, Results and Table 2](https://www.nejm.org/doi/full/10.1056/NEJMoa2314328) and the [UK Health Research Authority study summary](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/reshape-hf2-v-34-dated-15032017/) report device **250**, medical care **255**. [Ponikowski et al., JACC](https://www.jacc.org/doi/full/10.1016/j.jacc.2024.08.027) uses those true sizes in Table 1 when its history strata are added (device 165 + 85; control 168 + 87), but the Results prose and Tables 3–4 instead print device 255/control 250. The first-HF-admission and recurrent rows below preserve the printed outcome columns by their arm labels, not by their erroneous N headers. For direct validation, the NEJM randomized-arms Table 2 agrees with JACC on device/control 110/178 for HF admissions and 199/233 for all-cause admissions. This doesn't prove every other row or underlying model is error-free. Do not recompute published HRs/rate ratios from counts or divide recurrent events by randomized N to report participant risks.

## 20 source-located outcome comparisons

[JACC article and tables](https://www.sciencedirect.com/science/article/pii/S0735109724082330). Every row covers outcomes through 24 months. Count column is first qualifying events in Table 3; Table 4 is event totals including repeats where applicable. All CIs are 95%. The article reports Cox HRs for first events (Table 3 footnotes) and describes LWYY recurrent-event modelling (see Table 4 for exceptions and supplement for sensitivity). These are candidate trial-level inputs where the endpoint, comparator, analysis population and timing match; other rows remain a narrative/source-check layer.

| Outcome | Device count | Control count | Measure | Effect | 95% CI | JACC table | Notes |
| --- | ---: | ---: | --- | ---: | --- | --- | --- |
| First HF admission | 68 | 105 | HR | 0.57 | 0.42–0.77 | 3 | first event; 24-month competing-risk cumulative incidences 29% vs 44%; not KM |
| First CV admission | 92 | 112 | HR | 0.74 | 0.56–0.98 | 3 | first event |
| First admission for any cause | 105 | 122 | HR | 0.79 | 0.61–1.02 | 3 | first event |
| First HF admission or CV death | 90 | 120 | HR | 0.65 | 0.49–0.85 | 3 | time to first composite event |
| First HF admission or all-cause death | 97 | 127 | HR | 0.65 | 0.50–0.85 | 3 | time to first composite event |
| First CV admission or all-cause death | 116 | 133 | HR | 0.78 | 0.60–1.00 | 3 | time to first composite event |
| First CV admission or CV death | 110 | 127 | HR | 0.77 | 0.60–1.00 | 3 | time to first composite event |
| First admission for any cause or all-cause death | 126 | 138 | HR | 0.83 | 0.65–1.05 | 3 | time to first composite event |
| Total HF admissions | 110 | 178 | rate ratio | 0.59 | 0.42–0.82 | 4 | counts match NEJM Table 2; not people; keep only one estimate |
| Total CV admissions | 159 | 204 | rate ratio | 0.75 | 0.57–0.99 | 4 | recurrent events |
| Total admissions for any cause | 199 | 233 | rate ratio | 0.82 | 0.63–1.07 | 4 | counts match NEJM Table 2; not people; keep only one estimate |
| Fatal HF admissions | 9 | 12 | rate ratio | 0.71 | 0.30–1.67 | 4 | admission with death in hospital; not overall mortality; model unadjusted for country and etiology |
| Fatal CV admissions | 13 | 14 | rate ratio | 0.87 | 0.41–1.86 | 4 | admission with death in hospital; not overall CV mortality; model unadjusted for country and etiology |
| Fatal admissions for any cause | 16 | 21 | rate ratio | 0.73 | 0.38–1.40 | 4 | admission with death in hospital; not overall mortality |
| Nonfatal HF admissions | 101 | 166 | rate ratio | 0.58 | 0.42–0.82 | 4 | recurrent events |
| Nonfatal CV admissions | 146 | 190 | rate ratio | 0.74 | 0.56–0.99 | 4 | recurrent events |
| Nonfatal admissions for any cause | 183 | 212 | rate ratio | 0.83 | 0.63–1.10 | 4 | recurrent events |
| Total CV admissions and all-cause deaths | 210 | 271 | rate ratio | 0.74 | 0.57–0.95 | 4 | recurrent composite |
| Total CV admissions and CV deaths | 200 | 251 | rate ratio | 0.76 | 0.58–0.99 | 4 | recurrent composite |
| Total HF admissions and all-cause deaths | 161 | 245 | rate ratio | 0.62 | 0.47–0.82 | 4 | recurrent composite |

## Additional evidence; usable for checking or narrative, not a pooled input

- In JACC Figure 3, median days alive and out of hospital are **729 (Q1–Q3 443–755) vs 686 (301–743)**, as plotted. The article separately gives **1,067 vs 1,776** total HF inpatient days. The **13.9% vs 17.4%** time-loss result is described as death or HF hospitalization in the abstract, but death or **any** hospitalization in the Results. Hold that percentage from quantitative synthesis pending definition verification. Subtracting the two medians is not an estimate of the mean patient-level benefit. The COAPT Medicare-linked days-at-home endpoint is not interchangeable.
- Crossovers: JACC reports 38 procedures among 37 controls before 2 years and describes how specified post-baseline procedures could count as HF events. Supplementary Table 6 is the exact locator for two sensitivity definitions; the reported numerical estimates are not extracted here. Keep the treatment-policy analysis and any crossover sensitivity separate.
- [Protocol version 4, §7.7.4](https://aidfm-cetera.com/wp/wp-content/uploads/2022/02/02_RESHAPE_HF2_PROTOCOL_V4.0_20200219_clear.pdf#page=71) specifies TIMI major bleeding. **Device/control TIMI bleeding counts are still not verified.** The published four device-specific cases cannot substitute. The French HAS observational data cannot restore a missing randomized arm.
- FDA and registry records can cross-check a trial or supply unambiguous, eligible missing trial outcomes, but do not increase k when the cohort is already represented. Use aligned outcomes once per randomized cohort. Keep nonrandomized FDA and HAS follow-up narrative only unless separately scoped. COAPT five-year CV death stays labelled as discrepant (FDA/registry 48.8%/57.2% vs journal 49.0%/58.4%) pending definition/analysis reconciliation; no averaging or replacing the chosen primary value silently.
- [Earlier NCT01772108 registration](https://clinicaltrials.gov/study/NCT01772108) is linked to the RESHAPE program by the JACC Methods. Preserve it as an overlap/identity lead; do not assume these are independent randomized patients, pooled data, or verified arm results.

Internal checks: unique endpoint rows; fatal + nonfatal counts equal totals in both arms for all-cause, CV and HF admissions. These are consistency tests, not independent human verification.
