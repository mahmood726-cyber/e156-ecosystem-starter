# PSX-TB-01 — TB-PRACTECAL result-level evidence and crossover audit — 15 December 2026

Frozen protocol: 025b533c87a73e49be40d7bd788bcbe12abfc77e (blob e21d0a8d81cc59dfb3a24c1f84e514bdf5cb0a98). No amendment. Repository visibility confirmed private. No submissions, correspondence or publication.

## Source access and discovery
Indexed web searches (known item/reconnaissance, NOT exhaustive database retrieval):
- TB PRACTECAL final trial 2024 72 weeks randomization assessable modified intention to treat masked committee risk of bias Nyang'wa full text
- SMARTT tuberculosis 2026 42026006 supplementary regimen whole genome sequencing clinical outcomes full text
- TB-PRACTECAL statistical analysis plan primary endpoint 108 weeks changed 72 weeks protocol Nyang'wa 2021
- TB-PRACTECAL trial protocol 72 weeks 108 weeks primary endpoint amendment statistical analysis plan
- SMARTT Van Rie 2026 WGS precision medicine strategy repository full text 521 532 supplement

Official API probes failed on this date:
https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=rifampicin-resistant+tuberculosis&retmode=json&retmax=1
https://clinicaltrials.gov/api/v2/studies?query.term=rifampicin-resistant%20tuberculosis&pageSize=1
These are access probes, not protocol searches. Raw exports, counts, dedup and PRISMA remain unknown. No new candidate families or eligibility decisions; existing 11 plus two reconnaissance leads retained. No full SMARTT results beyond abstract located. No raw records or image bytes preserved.

Sources examined:
- Final TB-PRACTECAL DOI 10.1016/S2213-2600(23)00389-2, online 16 Nov 2023, print Feb 2024, PMID 37980911: https://pubmed.ncbi.nlm.nih.gov/37980911/
- MSF PDF (CC BY 4.0 per copyright statement, parsed text and rendered pp3,4,5,11 examined this run): https://scienceportal.msf.org/api/assets/8587/download/14681?filename=Nyang%27wa+et+al+2023+Short+oral+regimens+for+pulmonary+rifampicin-resistant+tuberculosis+%28TB-PRACTECAL%29-+an+open-label%2C+randomised%2C+controlled%2C+phase+2B-3%2C+multi-arm+multicentre+non-inferiority+trial.pdf
- Published protocol DOI 10.1186/s13063-022-06331-8, 2022: https://pmc.ncbi.nlm.nih.gov/articles/PMC9190445/ ; explicitly describes 72-week primary endpoint and planned revised SAP after stopping. Publication after stopping means it is not proof of pre-stopping specification.
- WHO evidence synthesis SAP https://www.ncbi.nlm.nih.gov/books/NBK588552/ is not the original trial SAP.
- SMARTT final abstract PMID 42026006 https://pubmed.ncbi.nlm.nih.gov/42026006/ ; no new route/time confirmation.

## New findings
Figure 1 reconciles both confirmatory arms. BPaLM: 151 randomized and dispensed, minus 13 baseline exclusions =138 mITT, one nonassessable in Table 2 =137. Control: 152 randomized, one not dispensed, eight eligibility exclusions, six post-randomization crossovers excluded =137. PP 125 and 83 respectively. Clinical composite is not purely microbiologic. Exclusion of crossovers is distinct from baseline eligibility and missing outcome data; allocation was disclosed after early stopping.
Enumerated fourteen hypothetical binary scenarios reinstating six control crossovers and one nonassessable BPaLM outcome, retaining other mITT restrictions. RD (BPaLM minus control) = 100*((16+x)/138-(56+y)/143), x in {0,1}, y in {0..6}. Range -31.7624 to -26.8420 percentage points. Descriptive worst/best-case arithmetic only, not actual outcomes, formal ITT, uncertainty interval, trial authors' sensitivity or proof of lack of bias. No pooling.
Safety is received-regimen analysis with post-switch events omitted; three grade 3 events after switch noted separately. This must not be represented as pure assignment effect or combined with BEAT treatment-window grade >=3 only.
New visually confirmed arm-name discrepancy on PDF p3 randomisation paragraph: BPaLC appears twice, but abstract and Figure 1 distinguish BPaL/BPaLC/BPaLM. Likely editorial repetition; no inference of invalid randomization. Also sample size rationale mentions 108 weeks vs 72-week primary; published protocol supports 72 weeks, original dated SAP and change history required. Do not allege selective reporting as established. Earlier post-2019 CI discrepancy unresolved. Supplement pp14–15,18,19–49 still needed.

## Artifacts/tests
- rob2/result-evidence-v0.3.json f7fb56ee90b57fef264610c6bb0b9c129165b813: 30 cards, six separate result IDs, ten new TB-PRACTECAL cards, all judgments blank. Prior 20 cards unchanged as JSON.
- rob2/evidence-review-v0.2.html 5ccab10154d6a0a497325d30843fbbfd6dacbb32: immediate evidence paraphrases/locations, yellow lines, named reviewers, independent JSON export; no official signaling or judgment. No autosave/import, browser/accessibility testing, or human verification.
- rob2/practecal-verification-v0.1.json e5067d31797600ed86c223af760aa6a310c0867c: 14 hypothetical scenarios; 17 JS assertions executed in connector isolate on generated JSON/HTML strings. Not a full upstream test run, no DOM tests. AllMeta shared/ma-studies-v1.js blob 8a6daf86fd90efc12ff78b344921cb77e782e647 re-inspected; normalization drops extra provenance and can omit invalid rows; sidecar and fail-closed prevalidation still required. No actual statistical engine execution or bus transfer.

## Simulated ten-perspective review (not human peer review)
Clinician: separate composite and biological outcomes. Statistician: bounds restricted to seven records, no inference. Cochrane: separate D2 and D3, received safety not assignment result. Librarian: no formal counts. Integrity: arm typo retained, not silently repaired. Editor: no claims of selective reporting without dated history. PMC technical: artifact not JATS or publication-ready. Peer reviewer: comparator changed during recruitment; indirectness separate from bias. Student: evidence visible with questions and plain labels. Engineer/accessibility: count and JSON embedding tested; actual keyboard/mobile/browser tests outstanding.

Synthesis human checklist blob dac61ffb941e9debeeacdec4116b5bfc77b868a4 and v1.32 AI extension blob a9f46a25bad4045d565b58ad1c790bffd8325609 re-fetched. Six core statuses: claim location Pass (limited inspected claims); source match Review needed (SAP/estimand); denominator Pass (limited Figure 1 arithmetic, not adequacy); calculation Pass (hypothetical formula only); mismatch Review needed; record/recheck Review needed (supplements). No whole-checklist completion or validation claims. No human decisions. Next: original trial SAP and supplements, SMARTT full methods, formal search recovery, actual AllMeta engine validation in isolated synthetic fixtures, review UI/adjudication and GRADE.
