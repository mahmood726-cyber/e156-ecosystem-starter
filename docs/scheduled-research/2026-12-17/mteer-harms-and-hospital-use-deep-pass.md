# M-TEER deeper data pass: randomized harms and admission burden

**17 December 2026, post-search addendum.** Same three trial families. This is a source-located working extraction, not independently human-verified; it does not change the main meta-analysis. Device assignment is shown first. Do not pool different thresholds, units, populations or time windows.

## RESHAPE-HF2: 13 results in the original 24-month adverse-event table

[Anker et al., NEJM, Table 3 and Safety](https://www.nejm.org/doi/full/10.1056/NEJMoa2314328); checked against Table 3 (p. 9 of the advance PDF) and the Methods/footnotes. Randomized arms: device 250; control 255. The broad Table 3 count header is not a license to treat all estimates as first-event hazards: its footnotes specify which models use recurrent events.

| Outcome key | Device | Control | Unit / analysis | Estimate type | Point | Lower 95% | Upper 95% | Check |
|---|---:|---:|---|---|---:|---:|---:|---|
| death-any | 51 | 67 | people | HR | 0.73 | 0.51 | 1.05 | KM 22.3% / 29.6%; keep separate from 142/142 over variable follow-up |
| death-cv | 41 | 47 | people | HR | 0.84 | 0.55 | 1.28 | cumulative incidence 17.8% / 20.4% |
| death-noncv | 10 | 20 | people | HR | 0.46 | 0.22 | 0.99 | exploratory; cumulative incidence 4.5% / 9.3% |
| unplanned-mitraclip | 8 | 25 | events for model | rate ratio | 0.32 | 0.14 | 0.7 | narrower than all unplanned TEER |
| unplanned-all-teer | 8 | 38 | events for model | rate ratio | 0.21 | 0.1 | 0.44 | 38 procedures among 37 controls per JACC; 35 control procedures by month 12 |
| mitral-surgery | 1 | 2 | people | HR | 0.51 | 0.05 | 5.58 | unadjusted |
| pci | 6 | 8 | people | HR | 0.74 | 0.26 | 2.12 | competing-risk estimates; no percent conversion from mixed printed notation in this ledger |
| cabg | 0 | 0 | reported count | — | — | — | — | both reported zero; not missing |
| stroke | 5 | 2 | people | HR | 2.5 | 0.48 | 12.9 | wide interval; no evidence of a definitive increase |
| mi | 3 | 3 | reported count; recurrent-event model | rate ratio | 1.02 | 0.14 | 7.52 | do not treat modeled estimate as HR |
| lvad | 1 | 2 | people | HR | 0.5 | 0.05 | 5.49 | unadjusted |
| transplant | 1 | 0 | reported count | — | — | — | — | no published comparative effect |
| icd-or-crtd | 7 | 7 | people | HR | 0.96 | 0.35 | 2.66 | ICD or CRT-D implant, not any pacemaker |

**What the main report does and does not give:** Among 250 assigned device, 248 underwent attempted repair and 244 received the implant; end-procedure echo was available in 243. The four published periprocedural cases were two hematomas, one pericardial effusion and one right atrial perforation requiring surgery. They are not the numerator for arm-by-arm TIMI major bleeding, nor is the control count zero. The [protocol §7.7.4](https://aidfm-cetera.com/wp/wp-content/uploads/2022/02/02_RESHAPE_HF2_PROTOCOL_V4.0_20200219_clear.pdf#page=71) defines TIMI major bleeding, but no arm-level count is established here. The [official JACC Word supplement](https://ars.els-cdn.com/content/image/1-s2.0-S0735109724082330-mmc1.docx) is located but not retrieved by the available route; its Table 6 remains the next crossover-sensitivity source. For timing, seven initial device procedures took place more than 30 days after randomization. Do not assume an event clock from procedure and one from randomization are interchangeable.

## MITRA-FR: 12- and 24-month serious adverse-event counts

[Iung et al., 2-year report, Table 1](https://academic.oup.com/eurjhf/article/21/12/1619/8210726), cross-checked at year 1 against [Obadia et al., original Table 2](https://www.nejm.org/doi/pdf/10.1056/NEJMoa1805374?download=true#page=7). Of 152/155 randomized, three controls were excluded over consent; the report's analyzed cohort is 152/152. These are counts as reported; 2-year Table 1 prints **rates per 100 patient-years** in parentheses, not percentages of randomized patients. No assumption of complete ascertainment or constant follow-up. Preserve the reported counts, not the follow-up paper's apparently inconsistent printed control MI 0–12-month rate (2 events alongside 0.2, not independently clarified). One-year implantation complications (21/144 attempts, device only) are separate.

| Outcome | Year 1 device | Year 1 control | Year 2 only device | Year 2 only control | Through year 2 device | Through year 2 control |
|---|---:|---:|---:|---:|---:|---:|---:|
| All prespecified serious adverse events | 125 | 121 | 4 | 7 | 129 | 128 |
| Transplant or mechanical cardiac support | 6 | 9 | 1 | 0 | 7 | 9 |
| Ischemic or hemorrhagic stroke | 7 | 1 | 0 | 2 | 7 | 3 |
| Myocardial infarction | 0 | 2 | 0 | 1 | 0 | 3 |
| Renal replacement therapy | 5 | 1 | 1 | 1 | 6 | 2 |
| Bleeding (modified BARC ≥2) | 11 | 6 | 2 | 0 | 13 | 6 |
| Infections | 28 | 27 | 4 | 3 | 32 | 30 |

## COAPT: comparator data and avoidable mismatches

- [Stone et al., original COAPT, Table 3 (PDF p9)](https://press.tctconference.com/wp-content/uploads/participants-database/nejm_-_coapt.pdf#page=9), device 302 vs control 312: 24-month stroke **11 vs 11**, HR **0.96 [0.42–2.22]** (same counts in [FDA Table 8](https://www.accessdata.fda.gov/cdrh_docs/pdf10/P100009S028B.pdf#page=28)); MI **12 vs 14**, HR **0.82 [0.38–1.78]**; LVAD or transplant **9 vs 22**, HR **0.37 [0.17–0.81]**. FDA Table 8 adjudicates MI only through 30 days; its later NAs are not zero. FDA's 30-day major bleeding **15 vs 3** cannot be pooled with MITRA-FR's 24-month modified BARC ≥2 counts. RESHAPE's recurrent MI rate ratio does not equal the COAPT first-event HR.
- [Beohar et al., COAPT renal study, 2-year results](https://pubmed.ncbi.nlm.nih.gov/35134897/): new end-stage renal disease **2.9% vs 8.1%, HR 0.34 [0.15–0.76]**; new renal replacement therapy **2.5% vs 7.4%, HR 0.33 [0.14–0.78]**. Secondary study of the same randomized trial; keep its endpoints and population separate from near-term renal injury. The [day-30 renal analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10382100/#sec3) has 9.7% vs 13.1% persistent worsening in 259/245 evaluable survivors without baseline ESRD and with required creatinine data; not an all-randomized AKI rate.
- [Giustino et al., COAPT Tables 3–4 and Figure 2](https://www.jacc.org/doi/full/10.1016/j.jacc.2022.08.803): first all-cause admission **200 vs 236, HR 0.76 [0.63–0.92]**; first non-CV admission **129 vs 132, HR 0.93 [0.73–1.18]**; fatal HF admission, first-event HR **0.47 [0.26–0.85]**. Do not merge with original COAPT 194/228 for first all-cause admission or use the recurrent counts as patient risks; the reports are parallel COAPT analyses, not independent. Original COAPT recurrent all-cause counts 474/610 and Giustino 496/643 at 24 months also differ; hold cross-report substitution.
- **Comparable description, not pool-ready:** COAPT Figure 2 median days alive and out of hospital **721 [IQR 446–731] vs 681 [289–726]**; RESHAPE-HF2 [Figure 3](https://www.sciencedirect.com/science/article/pii/S0735109724082330) **729 [443–755] vs 686 [301–743]**. Present both with their own follow-up conventions; do not pool medians or combine with a COAPT Medicare subset's days-at-home outcome. The RESHAPE values above 730 days call for checking the exact follow-up convention, not silently capping them.

## Regulatory cross-check and outstanding gaps

- [French HAS G5 assessment, pp11 and 26](https://www.has-sante.fr/upload/docs/evamed/CNEDIMTS-8053_MITRACLIP_G5_06%20janvier%202026_8053_avis.pdf#page=11): RESHAPE-HF2 12-month NYHA I–II OR printed as **2.23** in both places, while the primary NEJM Table 2 says **2.35**. The confidence interval (1.48–3.77) and observed-case proportions (74.5% and 58.5%) match. Prefer the primary report for that adjusted point estimate; record both as printed and do not average.
- [MITRADVANCE-HF registry](https://clinicaltrials.gov/study/NCT05292716): relevant randomized comparator, but status listed as unknown, last verified Aug 2024; estimated completion is not actual completion and no usable arm results were found on this pass. Not a fourth data-contributing trial.
- **Next clinical data to seek:** arm-by-arm RESHAPE TIMI major bleeding and renal replacement data; reconcile COAPT versus hospitalization companion definitions; seek a verified matching 24-month first-stroke endpoint definition for each parent before any sparse-event sensitivity. Twenty-four-month event counts now exist across all three trials (COAPT 11/11, MITRA-FR 7/3, RESHAPE 5/2), but the small counts, death as a competing event, differing analysis sets and lack of a reported MITRA-FR HR mean they should first be shown by trial, not forced into a common adjusted HR.

Reproducibility checks: year-1 plus year-2 counts reconcile for all 14 MITRA-FR outcome-arm pairs; the RESHAPE causes sum to the all-cause counts in both arms, and all 11 numerical effects fall inside their printed 95% limits. This is validation of our data handling, not of the underlying trials.
