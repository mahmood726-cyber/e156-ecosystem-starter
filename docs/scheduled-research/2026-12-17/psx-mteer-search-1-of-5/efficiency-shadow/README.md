# M-TEER search efficiency shadow test — 17 December 2026

**Recommended first worklist: 35 PubMed case cards (4 linked families and 31 still-unlinked reports), from 66 records.** Keep the surgery comparator as a separate control, and STAR and EDGEFIRM visible as distinct ongoing-trial records when building the registry view. This is a smaller first batch, not a claim that all human screening fits in 35 cards. No search records were discarded and no human eligibility decisions were made.

## What we reused

- Seed from the three trial families in [the prior RCT review](https://pubmed.ncbi.nlm.nih.gov/39918181/), compare an overlap update with an all-years safety backstop, and count misses individually. Last verified review search date 2 September 2024; for the comparison, start six months earlier. Seeds are retrieval evidence, not retrospective proof of eligibility.
- Apply the registry linkage discipline of [Synthesis Screener, formerly CardioTitan](https://github.com/mahmood726-cyber/synthesis-screener/blob/8fcc2ee4a08b0030b6e98b42e42a8fd8261087dc/src/cardiotitan/known_trials.py): known family grouping is a sorting aid. Use a unique structured accession or direct report-to-trial source verification, not a trial cited in somebody else's abstract. Keep conflicting or unresolved links as separate cards.
- Following [Synthesis Search](https://github.com/mahmood726-cyber/synthesis-search), preserve exact runnable strings, native translations, warnings, result identifiers, missed controls and registry comparisons. The prototype's historical benchmark estimates are not validation of this review.

| PubMed trial route | Native results | Plus known primary seed records | First case cards | Key limitation |
|---|---:|---:|---:|---|
| Ordinary design-signal update with overlap | 77 | 79 | 73 | Missed three pre-window report controls |
| Explicit comparator overlap only | 19 | 21 | 16 | Smallest on paper; missed the same reports, plus the surgery boundary |
| Two-speed overlap | 44 | 46 | 39 | Missed the same three pre-window report controls |
| All-years explicit medical comparator | 66 | 66 | 35 | Recovered all seven target-side publication controls; surgery boundary separate |

The seven target-side controls include the known primary and follow-up reports and the EDGEFIRM design article, which supplies no outcome results. The three overlap-only misses were the COAPT five-year and hospitalizations reports and the MITRA-FR two-year report. One attempted PubMed metadata fetch had no article entry for PMID 32644605; the identifier remains in the wider audit universe and is not treated as screened. Exact native queries produced no warning on the four compared variants.

### ClinicalTrials.gov

The randomized priority route returned **63** registry records and retained all six specified controls. The 29-record route requiring medical-comparator text missed RESHAPE-HF2 and MATTERHORN. Do not use the narrower rule alone. All 258 previously protected ClinicalTrials.gov entries, the separate German record and all 5,363 protected PubMed IDs remain available. None of these runs added previously unretrieved PubMed or ClinicalTrials.gov IDs.

### Before screening

The routes were tested retrospectively on known controls. Do not claim 100% recall, apply an automatic exclusion threshold, or count only the first batch as total human work. Close citation and database coverage review, reconcile the 154 OpenAlex work-ID route, and obtain independent search review. Set up an actual two-reviewer time test with deduplication, source retrieval and reconciliation included. No other review lane was reopened.

Reproduce the live comparisons with `python shadow.py ../additive-check-2041.json shadow.json` and `python registry-shadow.py`. JSON files here preserve the observed results and case groupings. The strict regrouping keeps any non-verified report with a conflicting registration in a separate unresolved card. This did not alter the 35-card count.
