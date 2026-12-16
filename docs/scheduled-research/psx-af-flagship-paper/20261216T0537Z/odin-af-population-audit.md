# ODIn-AF: randomized versus safety analysis populations
16 December 2026 | AI source reconciliation only | HOLD: incomplete formal search, zero human signoffs, no pooling or clinical recommendation.

Source: Schrickel JW et al., Clin Res Cardiol 113:1183–1199 (2024), online 3 Nov 2023, DOI 10.1007/s00392-023-02319-9, NCT02067182. [Original article](https://link.springer.com/article/10.1007/s00392-023-02319-9); [PDF](https://link.springer.com/content/pdf/10.1007/s00392-023-02319-9.pdf). Original PDF pages 9–11 (printed 1191–1193) visually inspected on 16 Dec 2026. Article CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); factual transcription and new calculations, not screenshots. Source file bytes/hash unavailable; no human source confirmation.

## Candidate source facts (withdrawal first)
| Outcome/population | Off OAC | On OAC | Locator |
|---|---:|---:|---|
| Randomized | 101 | 99 | Results, Table 2 |
| Restarted/stopped respectively | 10 | 2 | Results |
| End-of-participation treatment safety group | 93 | 107 | Table 3 |
| Clinical cardioembolic composite (includes TIA) | 0/101 | 0/99 | Table 2 |
| All bleeding (all minor) | 1/101 | 2/99 | Table 2 and discussion |
| Major bleeding | 0/101 | 0/99 | Table 2 footnote: all observed bleeds minor; derived candidate |
| Serious adverse events, safety population | 18/93 | 34/107 | Table 3 |
| Final MRI unavailable | 11 | 13 | Fig 2 and Results |
| MRI lesions observed | 0/90 | 2/86 | Fig 2, inferred evaluable denominators |
| Missing treated as failure (hypothetical analysis) | 11/101 | 15/99 | Results, reconstructed counts |

## Reconciliation and proposed RoB questions
- The apparently inconsistent SAE percentages resolve with actual treatment group denominators: 18/93 and 34/107. Ten withdrawal participants restarted, two continuation participants stopped. The comparison is not randomized assignment; recurrence-driven switching could confound SAE association. Do not substitute safety analysis for assignment estimand.
- Table 3 bleeding percentages appear to use randomized denominators despite safety headers: 2/107=1.87%, 1/93=1.08%, vs displayed 2.0%, 1.0%. Same counts in both tables; possible carried-over percentages, verify patient-level denominators and p-value methods, not a definitive corrected table. Narrative any-AE total 108 conflicts with Table 3 total 118 and sum 72+46=118. Clarify with original data if authorized; no outreach.
- Table 2 MRI row has 2 versus 0 while its footnote describes missing-as-failure. Results separately report 15.2% versus 10.9% (on vs off), consistent with 15/99 vs 11/101. Keep observed and imputed failure analyses distinct. Fig 2 observed no-lesion counts 84/90 on/off, with 2/0 lesions, and missing 13/11. Missing MRI is not a clinical stroke. Observed complete-case denominators 86/90, not all randomized. Neither analysis implies safety/equivalence.
- Clinical composite has zero observed events including TIA, so candidate zero clinical ischemic stroke/systemic embolism; check ascertainment and missing clinical follow-up before treating as fixed-time risk. Double-zero does not inform relative OR/HR. No clinical model or AllMeta run.
- Proposed human review: domains 2 (safety group switching), 3 (outcome-specific missingness), 5 (MRI analysis presentation). No final RoB2 or GRADE rating. No prior stroke population (discussion). Actual outcomes cannot be inferred for those lost to follow-up. No automatic exclusions.
- Arithmetic tests executed on the saved JS source in V8: 9/9. Not scientific validation. Independent R/model, browser/export integration and review pending. No screenshot redistributed.
