# Run 22 — 15 December 2026 — TB-PRACTECAL result-specific regulatory RoB 2 addendum
## Version and scope
Latest ledger read; repo visibility verified private. Protocol-only commit 025b533c87a73e49be40d7bd788bcbe12abfc77e lists only protocol/PROTOCOL-v1.0.md; current blob e21d0a8d81cc59dfb3a24c1f84e514bdf5cb0a98 matches previous record. No amendments. This is evidence staging, not an official completed RoB2 assessment. Prior 30-card dataset blob 558d683cfd9cd3dfdb4f8ec060fef8822d92b4bb preserved.
## Search and retrieval log (date 2026-12-15, exact retrieval time not captured)
Indexed query 1: TB PRACTECAL statistical analysis plan version 3 six switched participants EMA risk of bias Nyang'wa protocol SAP
Six visible hits:
- https://www.ema.europa.eu/en/documents/variation-report/dovprela-vr-0000258124-epar-assessment-report-variation_en.pdf#page=19
- https://jamanetwork.com/journals/jama/fullarticle/2666509 (not opened or processed; incidental index result)
- https://jamanetwork.com/journals/jama/articlepdf/2666509/jama_gamble_2017_sc_170004.pdf#page=4 (not opened or processed; incidental duplicate)
- https://www.ncbi.nlm.nih.gov/books/NBK588552/ (WHO synthesis SAP, not original trial SAP)
- https://link.springer.com/article/10.1186/s13063-022-06331-8 (published protocol inspected)
- https://encepp.europa.eu/encepp-toolkit/methodological-guide/chapter-12-statistical-analyses_en?prefLang=nl (not opened)
Indexed query 2: Cochrane RoB 2 effect assignment intervention deviations missing outcome data selection reported result signaling questions
Nine visible hits: Cochrane FAQ English and hr/ta/ms translations (four); Handbook chapter 8 (one); BMJ RoB2 PDF pages 3,4,5 (three); Cochrane guidance PDF p45 (one). URLs:
https://www.cochrane.org/learn/courses-and-resources/cochrane-methodology/risk-bias/about-risk-bias-2-rob-2
https://www.cochrane.org/hr/learn/courses-and-resources/cochrane-methodology/risk-bias/about-risk-bias-2-rob-2
https://www.cochrane.org/ta/learn/courses-and-resources/cochrane-methodology/risk-bias/about-risk-bias-2-rob-2
https://www.cochrane.org/ms/learn/courses-and-resources/cochrane-methodology/risk-bias/about-risk-bias-2-rob-2
https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08
https://eyes.cochrane.org/sites/eyes.cochrane.org/files/uploads/rob_2_bmj_sterne.pdf#page=5
https://eyes.cochrane.org/sites/eyes.cochrane.org/files/uploads/rob_2_bmj_sterne.pdf#page=3
https://eyes.cochrane.org/sites/eyes.cochrane.org/files/uploads/rob_2_bmj_sterne.pdf#page=4
https://www.cochrane.de/sites/cochrane.de/files/uploads/RoB_2.0_guidance_2019.pdf#page=45
Only English FAQ and handbook snippets used for methodological interpretation; PDFs of methods guidance not examined.
Provisional indexed dedup: 6 hits / 5 document groups first query; 9 hits / 4 document groups second query. No new trial families. Raw formal database export not available, counts/dedup/PRISMA unknown. Known-item API diagnostic URLs failed:
https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=37980911%5Buid%5D&retmode=json
https://clinicaltrials.gov/api/v2/studies/NCT02589782
EMA PDF retrieved and visually inspected pp20,33,34; subsequent text find failed. No original image bytes archived. No original trial SAP versions recovered. No formal eligibility decision.
## Evidence and interpretation
Five updated evidence questions for existing 72-week assignment-target composite, not a new outcome or trial. SAP v1 considered prespecified by EMA; SAP v2 superiority after interim; v3 switch exclusion after final visit. Protocol published 2022 describes planned interim after 90 per arm and stopping criterion, EMA distinguishes unplanned actual efficacy interim. Need actual DSMB charter and original SAP dates; do not treat these as necessarily contradictory. D2 intentional exclusions vs D3 missingness: no double counting; post-discontinuation follow-up limitations affect biological treatment-policy result differently than composite coding. EMA considered switcher sensitivity similar; actual estimates pending. No automatic downgrade for early stopping, no new RoB domain. EMA reports acceptable limitations for regulatory clinical utility; not equivalent to independent low-bias finding. No source crops; paraphrases only, no new clinical effect estimates.
## Artifacts and testing
- JSON five-card addendum 099647fadda3f0b31ff696002d0970f0493f3746
- replay f12513120952e8a094116e57067af7d7de62aefd
- offline HTML e1bd4515a0b5068925b2e3f47068d060e6532614
15/15 actual V8 assertions including 11 negative mutations; HTML script parsed with Function constructor, not executed in browser. Node replay saved but not run under Node. Validator is structural only, does not cryptographically authenticate prior blob or reviewer. UI draft export does not reconcile reviewers, lock identity, or implement official signalling responses; no adjudication or clinical authorization. No human signoffs. No new upstream execution. GLP1 apply_rob2.py blob 70d313e49f7585ad7dfc58f41df604e4ca488d3e re-inspected: trial/domain keyed and named import; do not use as-is for outcome/time/estimand. All 14 repos prior README coverage, source/tests incomplete.
## Synthesis and simulated multipersona review
General checklist dac61ffb941e9debeeacdec4116b5bfc77b868a4 and AI v1.32 a9f46a25bad4045d565b58ad1c790bffd8325609 fetched afresh. Core 1/2: source locations matched for these evidence questions; 3: population distinction supported, outcome linkage pending; 4: no fresh clinical calculation; 5: reconcile protocol/EMA interim timing and actual SAP; 6: preserve prior and updated evidence. A01/A02 review needed for chronology; A05 insufficient evidence for independent human validation, B07 insufficient evidence for native search. No L2/L3 clinical claim.
Simulated clinician: distinguish cure from stopping composite; statistician: distinguish planned threshold and realized look; Cochrane: separate D2/D3; librarian: require dated SAP and raw search; integrity: no new trial or fabricated decisions; editor: avoid unearned NI/superiority; PMC technical: no JATS validation; peer reviewer: recover sensitivity and adjudicate materiality; student: visible source paraphrases and questions; engineer/accessibility: labels, focus, non-color cues, no browser test. Chosen separate addendum to preserve prior review. 
Next: retrieve actual SAPs/DSMB charter and sensitivity table; integrate outcome-specific signalling and adjudication; native searches; acquired-resistance case reconciliation. No clinical pooling, submission, publication or correspondence.
