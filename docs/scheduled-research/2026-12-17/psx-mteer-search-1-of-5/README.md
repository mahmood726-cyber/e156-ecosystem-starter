# M-TEER search packet 1 of 5 — 17 December 2026

**Status: exact technical snapshot, not a completed literature search or a screening decision.** This is the active search; the other four lanes have not been reopened in this pass. Resolve the outstanding checks below before advancing to AF post-ablation. Do not begin formal screening before the search gate is signed off.

**Question.** In secondary mitral regurgitation, retrieve randomized evidence for transcatheter edge-to-edge mitral repair added to medical care versus medical care alone. Keep atrial and ventricular phenotypes distinguishable; retain alternative comparators, registrations, protocols and follow-ups for classification. Do not count reports as trials or use the search as a rule for excluding them.

| Route | Records | Use |
|---|---:|---|
| PubMed focused search | 165 | Shorter first-read route; NLM returned no query warnings on the rerun |
| First-read list with one explicit comparator control | 166 | Includes MATTERHORN as a comparator boundary, not an included trial |
| Wider current PubMed strategy | 4,759 | Sensitivity backstop, not truncated at the first-read route |
| Protected PubMed union | 5,351 | Previous 4,080 retained, plus additive retrieval and citation routes |
| Protected ClinicalTrials.gov union | 258 | Previous 222 retained; official all-status searches and identifier check |
| German registry | 1 linked accession | Separate from ClinicalTrials.gov counts |
| Human eligibility decisions in this snapshot | 0 | No screening performed |

This priority list has different logic from the earlier 220-record queue: it uses the intervention, indication and medical comparator, with a randomized-study signal, key trial titles and direct report IDs. All earlier priority, broader and registry records are retained in the protected inventory. The 166 is not a human workload estimate. Targeted 2025–17 Dec 2026 PubMed gap check returned 175 IDs, not 175 new trials.

## Controls and source routes

- [COAPT primary](https://pubmed.ncbi.nlm.nih.gov/30280640/), [five-year follow-up](https://pubmed.ncbi.nlm.nih.gov/36876756/) and [hospitalization analysis](https://pubmed.ncbi.nlm.nih.gov/36357085/) are one trial family, NCT01626079. Separate horizons and endpoint definitions.
- [MITRA-FR primary](https://pubmed.ncbi.nlm.nih.gov/30145927/) and [24-month follow-up](https://pubmed.ncbi.nlm.nih.gov/31476260/) are one family, NCT01920698. Both recovered without a strict filter.
- [RESHAPE-HF2 primary](https://pubmed.ncbi.nlm.nih.gov/39216092/) links to NCT02444338. Do not infer the eligible-study total from benchmarks.
- [MATTERHORN](https://pubmed.ncbi.nlm.nih.gov/39216093/) links to NCT02371512 and compares with surgery. It was missing from the focused check as expected; explicitly retained. [CLASP IID/IIF](https://clinicaltrials.gov/study/NCT03706833) compares devices. Neither boundary control is a final eligibility verdict.
- [EDGEFIRM design](https://pubmed.ncbi.nlm.nih.gov/42503500/) points to [DRKS00039479](https://drks.de/search/en/trial/DRKS00039479), which showed recruiting. ClinicalTrials.gov returned zero for the exact acronym query, not zero global registrations. [STAR](https://clinicaltrials.gov/study/NCT07414225) is a separate Chinese trial; official ClinicalTrials.gov data showed recruiting and no posted results when checked. Their article or registry entries were already retrieved in the prior broad search where applicable; this pass verified identity and separated the families.
- Prior RCT reviews [PMID 39918181](https://pubmed.ncbi.nlm.nih.gov/39918181/) and [PMID 41549691](https://pubmed.ncbi.nlm.nih.gov/41549691/) are search maps. Both report the same three main trial families. PMID 39918181 reports database searches through 2 September 2024. A reliable search cutoff for PMID 41549691 was not extracted here; this pass deliberately overlaps 2025 and retains the all-years routes.
- PubMed backward and forward citation requests were run for seven named seeds. Exact route IDs are retained; 537 PMID hits came in via citation links outside the previous and newly run PubMed strategy. Empty backward PubMed results reflect link availability, not articles without references. OpenAlex supplied 154 distinct backward work IDs across eight seeds; the batch PMID crosswalk returned HTTP 429. A direct publisher fallback reached three Europe PMC timeouts and a publisher HTTP 403; the attempts are logged in `publisher-backward.json`. All 154 original identifiers are retained as a separate unresolved route, not excluded or added to the PubMed count. The German registration came from the trial design full text and was checked at the registry.

## Search quality review and remaining gates

- Searcher check against [PRESS](https://pubmed.ncbi.nlm.nih.gov/27005575/) and [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z): compared PICO concepts, Boolean grouping, index terms, older repair synonyms, trial/device aliases and date/limit scope; reviewed native PubMed translations and warnings; replaced unrecognized priority phrases with adjacency search, then reran; confirmed the earlier exact accession sets are subsets of the new union. The broad route has no RCT/language/date requirement; the study-design signal only changes read order.
- Finish mapping or otherwise resolving the 154 citation work IDs from publisher reference lists, a permitted crosswalk or an explicitly justified amended citation approach. Check additional trial-registry coverage (DRKS was a targeted confirmation, not a multilingual registry sweep) and access to CENTRAL/Embase or document a protocol-backed coverage limitation. PubMed plus ClinicalTrials.gov are not a claim of exhaustive coverage.
- Independent human search review not yet obtained. Preserve all records and finalize the inventory only after remaining technical checks and the independent review are recorded. During any human-only wait, next lane may be prepared per the sprint plan, but no incomplete search is declared finished and no formal screening is started.

## Reproduce

`python run.py input.json search-mteer.json`; `python addon.py`; `python freeze.py`. These are live requests; date and results can change. The checked-in `search-mteer.json`, `extra-checks.json` and `frozen-inventory.json` are the dated outputs. The last filename means immutable checkpoint, not a locked final search. The current corrected focused query is the one saved under `focused_first_read`; a superseded diagnostic is stored separately. Only bibliographic identifiers and small factual registry fields are carried forward. No patient information, human decisions or controlled-access full texts are included.
