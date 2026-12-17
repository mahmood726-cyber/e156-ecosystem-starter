# Search-first checkpoint — 17 December 2026

The 58-record reviewer packet is an unchanged pilot queue. It has no recorded independent eligibility decisions and does not determine the final abstract workload. **Finish and independently check retrieval before formal screening.** The existing 955-record PubMed priority route also remains untouched.

## Actual additive runs

Each count is unique accession IDs within the named review and database, not a trial count. The right columns include all earlier results as well as the newly run all-years aliases. The wider routes are retained, not promoted wholesale to a first-pass workload.

| Review | PubMed live / preserved union | ClinicalTrials.gov live / preserved union |
|---|---:|---:|
| M-TEER | 4,068 / 4,080 | 219 / 222 |
| AF post-ablation | 2,772 / 2,772 | 121 / 134 |
| Short-course RR-TB | 2,350 / 2,978 | 131 / 207 |
| Vivax recurrence | 1,283 / 1,432 | 97 / 98 |
| Finerenone CV | 1,368 / 1,370 | 417 / 417 |

The revised all-years M-TEER query now finds both the original and two-year MITRA-FR reports. The search does not depend on the word *secondary*, RCT indexing, or a date restriction on those reports. All preselected control IDs are present in the live-or-retained routes; this is not validation against unknown eligible trials.

Finerenone's 417 registry records are deliberately broad. The separate ingredient/intervention check returned 112 and retrieved all six specified control registrations. Retain the 417 route and treat the 112 as a possible work-order aid only, not an exclusion or evidence that all relevant trials are included. The other clinical registry routes likewise retain all statuses and do not require posted results.

Exact queries, timestamps, returned ordered IDs and route-specific differences are in the JSON. The reference inputs are the [frozen route snapshot](https://github.com/mahmood726-cyber/e156-ecosystem-starter/blob/e1756ef6acdfe7d374695192275f30e04f0afbb4/docs/scheduled-research/2026-12-17/psx-protected-search-routing/base-routes.json) and [shadow gap tests](https://github.com/mahmood726-cyber/e156-ecosystem-starter/tree/7ed7f4b2cd1fc56294b483dc03d11f0e36517272/docs/scheduled-research/2026-12-17/psx-shadow-gap-checks-2000). Run from this directory: `python search_first.py ../psx-protected-search-routing/base-routes.json`. The additional ingredient diagnostics record their exact request URLs.

## Gate still open

- Clarify finerenone population and shared-cointervention scope, keep all family/parent controls, and document that PubMed plus ClinicalTrials.gov are not the whole literature universe.
- Complete and log backward/forward citations and an independent search-strategy check. Document limits, exact runnable strings, retrieval date and sources under [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z). Additional sources, if not used, remain an explicit coverage limitation.
- Then freeze the review-specific candidate inventories and issue blinded work packets. Do not count routing or candidate extraction as independent screening. Do not use AI to exclude or claim a one-hour review from retrieval counts.

[Known report and registry controls](known-record-controls.md) are retrieval and study-link tests, not prior eligibility decisions.
