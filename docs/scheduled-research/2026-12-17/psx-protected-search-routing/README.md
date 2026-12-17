# PSX search and screening: retained coverage, quicker routing

17 December 2026. This is a tested navigation layer and an AF search pilot, not validated exclusion software or a new set of review decisions.

## Workflow

1. Import earlier reviews' actual included-study lists as candidates. Record each prior review's exact reported search date, question and databases; do not manufacture a cutoff if the date or question does not match. Link individual reports to explicitly curated trial families while retaining all potentially useful reports; when a report spans trials, link it to all candidate parents and adjudicate the overlap. Do not infer identity from the first registry identifier, acronym or title alone.
2. Add a sensitive gap search (including publication and PubMed creation date, plus a measured overlap), registry searches and backward/forward citations. Narrow terms and known-study hints move records up the queue; no AI exclusion and no automatic carry-forward of prior decisions. Keep older, unindexed, ongoing and record-link-only candidates accessible; do not equate unavailable abstract, full text or registry results with exclusion.
3. Where a decisive full report or registry record is available, navigate there first. Use title/abstract where it adds information. Still record two independent human full-text eligibility decisions and adjudicate them separately. Keep model suggestions, reviewer A, reviewer B and reconciled decisions apart. A record may appear across reviews: join on review ID + record type and ID, never PMID alone. Preserve denominators for abstract, full-text and registry reads, unresolved retrievals, disagreements and total human person-minutes.
4. Test improvements in shadow mode before replacing any established route. Preserve all legacy exact IDs. Use same-review independent controls and prevent leakage by trial/report family. Keep training/prior development apart from frozen tests. No estimate of recall or one-hour completion follows from these route counts.

Sources for the design: [included-only-search](https://github.com/mahmood726-cyber/included-only-search/blob/79815e79d9621f9533741fd36aab0f71ab3b9db9/PROTOCOL.md) (reuse search-date provenance, seed lists, term variants and overlap comparison); [Synthesis Screener, formerly CardioTitan](https://github.com/mahmood726-cyber/synthesis-screener/blob/2d8058b18abb794ba2622e06475e5e886bf2acda/README.md) (reuse record keys, registry and PubMed input handling, and independent review patterns, not Claude, automatic exclusion or assumed performance). The narrow strategy was selected on development data and is not validated here.

## Five-review executable check

```sh
python route_review_candidates.py base-routes.json --ledger navigation-ledger.json
python -m unittest -v test_route_review_candidates.py
```

Input is the exact public [five-review search snapshot](https://mahmood726-cyber.github.io/scheduled-meta-analyses/psx-screening-route-2026-12-17.json), byte hash in the summary. Results preserve 8,917 review-scoped PubMed keys including one outside-query citation seed, plus 713 review-scoped registry keys; 955 are already marked priority. These totals are summed across five reviews, not deduplicated across them. Existing source-only reviewer packets remain distinct: no reviewer disposition was imported or written. Navigation statuses are recommendations for where to look, not actual human workload.

## AF search stress test

The [prior review](https://academic.oup.com/ehjopen/article/6/3/oeag067/8688711) reports searching through 13 November 2025. In the separately recorded 19:50 UTC PubMed rerun:

| Route | Citations retrieved |
|---|---:|
| Broad terms, publication date since prior review | 288 |
| Also accept citation creation date | 295 |
| Broad publication or creation date, 12-month overlap | 445 |
| Tight trial-keyword route since the cutoff | 51 |

The tight route recovered OCEAN but not ALONE-AF or ODIn-AF; the prior included list found all three. The overlap recovered ALONE-AF, but not the older ODIn-AF. Keep the 394 IDs inside the overlap but outside the tight route protected; do not subtract them from the established review search. OCEAN is a comparator check as well as a retrieval control. The artifact contains executable PubMed syntax, translated queries, ordered IDs and exact differences, not eligibility, precision or recall.

## Next checks

Run one credible prior-search-date pilot per remaining review, without hard date cutoffs on older/access-limited evidence. Re-run protected and registry routes with explicit dates and report any new candidates. Use the blinded packets to measure actual source routing, eligible misses and total workload; hold any route promotion until reviewed. Do not label this RAISE compliance or review completion.
