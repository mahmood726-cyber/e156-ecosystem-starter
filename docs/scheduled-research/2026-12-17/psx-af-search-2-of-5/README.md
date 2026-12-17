# AF after ablation, search lane 2 of 5

Initial sequential checkpoint, 17 December 2026. Started after the project owner signed off the M-TEER search snapshot. These are prioritization diagnostics, not trial eligibility decisions.

The [prior randomized-trial review](https://pubmed.ncbi.nlm.nih.gov/42282058/) searched three databases through 13 November 2025. Use its trial list as a map, not as the search boundary. The newer [November 2026 accepted review](https://doi.org/10.1186/s12959-026-00948-4) has no verifiable last-search date in the abstract.

| Live route | Records | Controls found or missed |
|---|---:|---|
| PubMed all-years withdrawal strategy | 140 | Found ODIn-AF, ALONE-AF results and OCEAN; not the ALONE-AF protocol |
| PubMed explicit post-ablation wording | 54 | Missed OCEAN and ALONE-AF protocol |
| PubMed six-month overlap | 39 | Found OCEAN and ALONE-AF results but missed older ODIn-AF and ALONE-AF protocol |
| ClinicalTrials.gov randomized priority | 75 | Retained all five known registrations |
| ClinicalTrials.gov with withdrawal wording mandatory | 37 | Missed OCEAN and ALONE-AF registrations |

The exact protected union remains **2,772 PubMed IDs and 134 ClinicalTrials.gov IDs**; none of the five new variants added an ID outside it. Keep all previous accessions. Tight routes should guide order only until citation/source coverage, trial-family mapping and independent search review are recorded. Do not process JAMA full text automatically. Distinguish aspirin substitution (OCEAN), intermittent strategy (POCKET), registry-only OAT, and ODIn-AF's MRI measures from clinical endpoints. No official eligibility decisions, no review counts, and no downstream lane opened.

Next: extend source and citation coverage beyond these diagnostics, group overlapping trial reports conservatively, and audit what a combined first pass would still miss. Exact outputs: [PubMed and registry variants](af-shadow.json), [preserved record union](af-reconciliation.json), and [runnable queries](af-shadow.py).
