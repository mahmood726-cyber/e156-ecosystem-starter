# Run 18 — 15 December 2026 — acquired-resistance companion staging

## Version and scope
Private synthesis-global / psx-tb-01 only. Read cumulative ledger blob f5f6dcb6ccb3f7001316bbed20aaa823e4ac896b and protocol v1.0 blob e21d0a8d81cc59dfb3a24c1f84e514bdf5cb0a98; original protocol-only commit 025b533c87a73e49be40d7bd788bcbe12abfc77e confirmed to contain only psx-tb-01/protocol/PROTOCOL-v1.0.md. No amendment. Read actual extraction v0.4 blob a8a49b9a0a44d09db65452b75c8ebbeb261dbc49 and semantic comparator blob 1d494c834b4599d94dd2f760481f62f4fafd6d74. This is an addendum, not an overwrite of existing extraction or fingerprinted analysis package. No new upstream repository test execution.

## Search log (15 December 2026, exact queries; indexed known-item retrieval, NOT formal search)
1. Rofael TB PRACTECAL genomic acquired resistance 43160239 Lancet Microbe December 2026 full text bedaquiline
2. TB PRACTECAL acquired resistance genomic Rofael 2026 full text BPaLM
Official native API diagnostics attempted:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=43160239%5Buid%5D&retmode=json — inaccessible via web tool.
- https://clinicaltrials.gov/api/v2/studies/NCT02589782 — inaccessible via web tool.
Eight visible indexed results across both queries (engine output aggregated; per-query counts unavailable):
1. https://pubmed.ncbi.nlm.nih.gov/43160239/ — primary abstract, DOI 10.1016/j.lanmic.2026.101590.
2. https://www.booksci.cn/literature_d46633.htm — journal listing, same DOI.
3. https://webofmedicine.ai/study/43160239 — same abstract, derived page.
4. https://magazine.ospfound.org/2026/12/11/phenotypic-and-genomic-analysis-of-baseline-and-acquired-drug-resistant-variants-in-mycobacterium-tuberculosis-isolates-a-secondary-analysis-of-the-tb-practecal-trial/ — same abstract, derived page.
5. https://link.springer.com/article/10.1186/s42269-026-01507-7 — different narrative review, not assessed for references.
6. https://nowallmed.com/a/phenotypic-and-genomic-analysis-of-baseline-and-acquired-drug-jaj8rz/ — same abstract, derivative interpretation not used.
7. https://m.booksci.cn/literature/149614578.htm — same final report, derivative.
8. https://papers.ssrn.com/sol3/Delivery.cfm/542333f5-6759-4593-9791-9045c858d4a8-MECA.pdf?abstractid=5941233&mirid=1 — likely preprint of same companion report; indexed excerpt only; exact version reconciliation pending.
Six hits map to final report, one candidate earlier version, one unrelated narrative review. One existing trial family from companion, zero newly established trial families; no formal exclusions. DOI resolver and SSRN PDF open failed, as did searches within SSRN PDF for Table 2 and recurrences. No PDF inspected or screenshot obtained. Native search raw results, dedup and PRISMA counts unknown, not zero. Visible URLs above are not raw database exports. No full article obtained.

## Scientific additions
20 provisional fields trace to final indexed PubMed abstract Findings, with units, scope and explicit lack of source byte hash. Baseline isolate versus participant units kept separate, recurrence partition 8+3=11 and sequenced subset 7/8. Two BPaL acquired bedaquiline resistance cases, one overlapping clofazimine resistance case; no inferred BPaLM or control zeros, no rate based on all randomized participants, no use of 16% sequencing reads as patient risk. Exact week anchor and abstract week 16 wording remain unresolved. Report-wide absence observation stored as qualitative text, not numeric arm-level zero. Full text, susceptibility denominators, at-risk arm population and time window unresolved. No analysis of actual comparative effect. No change to protocol or original field ledger. Prior data remain unverified.
- JSON c01baec84280078e39a42d170095c0af39471b32
- HTML 88a59f7a36a1c2d27ebce164e528a56d0cedcf85
- Test output c84f901cf7dc7255865538dfacd54d9e13f299ef
20/20 V8 assertions executed: arithmetic/partition, uniqueness, mutation rejection for invalid trial family, arm, unit, overlap, invented counts, human status, source-byte hash, export and authorization. HTML inline script syntax parsed; no browser or accessibility test. Test function executed in tool but not saved as standalone replay code this run. HTML uses visible labelled transcriptions, yellow left border and arrow, native labelled controls and named decision export. Exports source snapshot and untrusted draft; not digest-bound, no verified import/comparison, no independent adjudication, no reviewer authentication, no autosave, no source crops. Does not feed AllMeta. No human decisions.

## Synthesis limited checks and simulated review
Re-fetched general checklist dac61ffb941e9debeeacdec4116b5bfc77b868a4 and AI v1.32 a9f46a25bad4045d565b58ad1c790bffd8325609. Core 1 limited pass for DOI/PMID/date/abstract location, full version history insufficient. Core 2 review needed for unit/population/timepoint; core 3 insufficient for comparative denominator; core 4 limited pass for partition arithmetic, not an effect estimate; core 5 review needed for week wording and participant/isolate units; core 6 limited pass for versioned addendum and actual tests, reproducible test script outstanding. A02/B02 limited pass for family identity and distinct report mapping; A05 insufficient; A06/A07 review needed for non-digest-bound draft and missing full source; B07 insufficient for native record flow. No full checklist audit or L2/L3 claim.
Simulated clinician: distinguish BPaL from BPaLM. Statistician: preserve unknown counts; no risk ratio. Cochrane: retain companion, not separate randomized study. Librarian: exact queries and visible sources preserved; formal search unavailable. Integrity: no invented source image or signature; digest pending. Editor: no efficacy or resistance conclusion from abstract-only staging. PMC technical: no JATS or browser validation. Peer reviewer: separate recurrence ascertainment and drug susceptibility testing populations. Student: visible evidence/labels but require source visit, no shortcut approval. Engineer/accessibility: native controls and focus styles, syntax check only, independent DOM/keyboard tests required. No publication, submission, external correspondence or clinical pooling.
## Next
Retrieve full genomic report and supplement lawfully; test reviewer UI in actual browser, save standalone reproducible validation, integrate only after digest-bound versioned review and semantic adjudication. Continue official search recovery and SMARTT/BEAT source resolution.