# Search access and candidate reconciliation — 15 December 2026
Protocol-only commit: 025b533c87a73e49be40d7bd788bcbe12abfc77e (fetch confirmed sole changed file protocol). Repository private. Protocol unchanged. Work below occurred after protocol, before formal complete database retrieval; all observations are AI proposals, not verified inclusion or extraction.

## Direct search attempts
PubMed UI (equivalent spelling of MeSH field tag):
https://pubmed.ncbi.nlm.nih.gov/?term=%28tuberculosis%5BMeSH%20Terms%5D%20OR%20tuberculo%2A%5Btiab%5D%29%20AND%20%28%22Tuberculosis%2C%20Multidrug-Resistant%22%5BMeSH%20Terms%5D%20OR%20rifampicin-resistan%2A%5Btiab%5D%20OR%20rifampin-resistan%2A%5Btiab%5D%20OR%20multidrug-resistan%2A%5Btiab%5D%20OR%20drug-resistan%2A%5Btiab%5D%20OR%20MDR-TB%5Btiab%5D%20OR%20RR-TB%5Btiab%5D%20OR%20pre-XDR%5Btiab%5D%20OR%20XDR-TB%5Btiab%5D%29%20AND%20%28randomized%20controlled%20trial%5Bpt%5D%20OR%20controlled%20clinical%20trial%5Bpt%5D%20OR%20random%2A%5Btiab%5D%20OR%20trial%5Btiab%5D%20OR%20noninferior%2A%5Btiab%5D%20OR%20non-inferior%2A%5Btiab%5D%20OR%20allocat%2A%5Btiab%5D%29
ClinicalTrials.gov official API: https://clinicaltrials.gov/api/v2/studies?query.cond=Tuberculosis&query.term=%28rifampicin%20OR%20rifampin%20OR%20multidrug%20OR%20MDR%20OR%20RR-TB%20OR%20XDR%20OR%20drug-resistant%29&pageSize=100&countTotal=true
Both direct URL requests returned web-tool inaccessible errors, not database zero hits. No complete raw results, translations, count, pagination or PRISMA denominator available. Do not treat indexed search results as formal search. API migration guide confirms query.term and /api/v2/studies, pagination maximum 1000: https://clinicaltrials.gov/data-about-studies/api-migration. Exact run time not captured, date recorded only.

## Supplemental indexed web discovery (not database-complete)
Queries actually sent:
- site:clinicaltrials.gov/data-api/api study search query.cond query.term pageToken API v2
- site:pubmed.ncbi.nlm.nih.gov rifampicin resistant tuberculosis six month all oral randomized SMARTT BEAT TB PRACTECAL STREAM
- 10.1186/s12879-026-14979-9 network meta analysis tuberculosis search date
- site:pubmed.ncbi.nlm.nih.gov TB PRACTECAL final results randomized 72 weeks 2024
- site:clinicaltrials.gov NCT05017324 NCT04062201 NCT02589782 tuberculosis
- NExT tuberculosis trial NCT 6 month all oral Esmail 2022 full text 24 months
- NExT trial Esmail NCT tuberculosis 6 to 9 months randomized registration NCT
- rifampicin resistant tuberculosis randomized six month all oral treatment regimen trial NExT SMARTT BEAT TB PRACTECAL six month other randomized 2026
- site:pubmed.ncbi.nlm.nih.gov rifampicin resistant tuberculosis six month oral randomized trial China 2025 2026
Indexed result record below is a selected candidate inventory, not a complete raw export. Dedup by stable trial ID and report PMID; no automated exclusions. No human screening.

## Critical new candidate and design discrepancy
NExT, NCT02454205, PMID 35175905, DOI 10.1164/rccm.202107-1779OC, published 15 May 2022. https://pubmed.ncbi.nlm.nih.gov/35175905/ ; institutional full-text copy https://wiredspace.wits.ac.za/server/api/core/bitstreams/a98dc677-860b-4fdf-9d95-6fe580aa837c/content#page=3 .
Abstract calls intervention approximately six months. Methods, p1216, Randomization and Treatment, describes duration up to nine months according to culture conversion; comparator >9 to 20 months. Keep pending A vs B adjudication: whether intended six months with clinically indicated extension versus planned response-adapted six-to-nine-month strategy under frozen v1.0. Verify protocol and registry; do not decide by favorable result. Main outcome at 24 months, outside 72–84 week primary window, and includes drug substitution as failure. Do not force it into primary pool even if trial eligible. PDF text accessed; screenshot request on PDF page index 2 failed, no crop stored; evidence labelled paraphrase, not screenshot. Copyright ATS 2022; no copied figure or full text in repo.

## Report linkage and scope decisions
| Candidate | Identifiers / source | Proposal pending human |
|---|---|---|
| TB-PRACTECAL | NCT02589782; interim PMID 36546625; final PMID 37980911, 2024 Feb, https://pubmed.ncbi.nlm.nih.gov/37980911/ | Same trial, link reports. Prefer final stage-2 BPaLM vs concurrent care when eligible; never pool interim and final as independent. |
| BEAT Tuberculosis | NCT04062201; PMID 42341301, https://pubmed.ncbi.nlm.nih.gov/42341301/ | A candidate; 76-week successful outcome, compare composite components and assignment population. Publisher online 24 Jun 2026 vs PubMed issue 25 Jun. |
| SMARTT | NCT05017324, PMID 42026006, https://pubmed.ncbi.nlm.nih.gov/42026006/ | A candidate, primary bacteriologic outcome; clinical mITT secondary, ascertain exact follow-up. Registry researcher view https://clinicaltrials.gov/study/NCT05017324?tab=table shows estimated enrollment 248 and unknown status (not evidence of actual trial sample); linked publication necessary. |
| NExT | NCT02454205, PMID 35175905, as above | A/B pending; distinct 24-month primary endpoint; keep. |
| endTB-Q | NCT03896685, PMID 40683298, https://pubmed.ncbi.nlm.nih.gov/40683298/ | B candidate from v1.0, not newly verified. |
| TB-TRUST | PMID 41297761, https://pubmed.ncbi.nlm.nih.gov/41297761/ | B candidate, week 84; verify registry. |
| China severity-stratified trial | PMID 42372949, https://pubmed.ncbi.nlm.nih.gov/42372949/ | Newly surfaced 2026 trial, 259 randomized; shorter duration varies by radiographic severity, 18-month control, outcome anchored six months after treatment cessation. Exact regimen durations and registry pending; retain unscreened. |
| STREAM stage 2 | ISRCTN18148631; PMID 36368336 and 39366400, https://pubmed.ncbi.nlm.nih.gov/36368336/ | Six-month arm includes eight weeks injectable; nine-month arm oral. Proposed ineligible short contrast, retain until source-linked human review. Link follow-up; not separate trial. |
| endTB | NCT02754765, PMID 39879593, https://pubmed.ncbi.nlm.nih.gov/39879593/ | Nine-month experimental arms; proposed ineligible short contrast, retain for human review. |
 
Recent NMA Kumar et al DOI 10.1186/s12879-026-14979-9, https://link.springer.com/article/10.1186/s12879-026-14979-9, published 8 Dec 2026, submitted 18 Sep 2025, accepted 30 Nov 2026. Accessible text did not establish search cutoff or coverage of 2026 RCTs; do not infer omission from submission date. Need full methods and included-study list before claiming novelty.

## Simulated reviewer issues and dispositions
Clinician/methodologist: do not use trial title to infer duration stratum; NExT retained, adjudication pending. Statistician: different assessment anchors and treatment substitutions invalidate automatic pooling; no estimate computed. Librarian: direct searches failed; capture runnable API queries and full raw pages rather than invent counts. Integrity/editor/PMC: cite final vs interim and distinguish retrieved text from unavailable screenshot; no readiness claim. Student/accessibility: future screening cards must label proposed stratum and open question in plain language. Software engineer: use structured source IDs and fail-closed retrieval status, tests pending. Not external peer review.

## Supplemental registry confirmation (same run)
Further direct API access attempts failed: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=rifampicin-resistant%20tuberculosis&retmode=json&retmax=0 and https://clinicaltrials.gov/api/v2/studies/NCT02454205. This was a connectivity probe, not formal retrieval. Additional indexed web queries: `site:clinicaltrials.gov NCT02454205 NExT 6 month nine month treatment study` and `42372949 radiographic severity stratified tuberculosis duration regimen 2026 6 9 12 months`.
NExT registry https://clinicaltrials.gov/study/NCT02454205 (last update posted 29 Sep 2021), Study Overview > Brief Summary explicitly describes the investigational strategy as six-to-nine months without injections. This corroborates the paper Methods and strengthens provisional stratum B classification (not a confirmed human decision). Registry history https://clinicaltrials.gov/study/NCT02454205?a=6&tab=history shows multiple versions; retrieve original allocation rules, not merely latest summary. No structured JSON or posted results obtained. The earlier pending A/B proposal is superseded by provisional B; retain all evidence and do not alter the frozen protocol.
China severity-stratified RCT DOI 10.1016/j.cmi.2026.06.026; published online 29 Jun 2026, issue December 2026. Full text still needed. Abstract does not establish the intervention duration, so no stratum assignment. New narrative review map https://www.mdpi.com/2079-6382/15/12/1211 reports PubMed search 9 Oct 2026; inspect its 28 trial/analysis entries in next run; no claim of completeness.
