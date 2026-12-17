# Shadow gap-search checks for five PSX reviews

17 December 2026, 20:00 UTC checkpoint. Live PubMed retrieval diagnostics against a dated shortlist of already known, *not necessarily eligible*, reports. Earlier routes, wider searches, registry retrieval, citation chaining and human review remain in place. No record was screened out and no final decision was written.

| Review | Broad overlap | Tight recent priority | Retained non-priority | Known mapped reports found by untimed concept query |
|---|---:|---:|---:|---:|
| M-TEER | 1,366 | 91 | 1,275 | 3/5 initially; 5/5 after vocabulary probe |
| AF post-ablation | 445 | 70 | 375 | 6/6 |
| Short-course RR-TB | 1,131 | 81 | 1,050 | 5/5 |
| Vivax recurrence | 270 | 27 | 243 | 6/6 |
| Finerenone CV | 1,023 | 217 | 806 | 5/5 |

"Retained non-priority" is a set difference within this diagnostic; it is not a new abstract workload or a recommendation to stop screening. The broad routes cover a 12-month overlap on either publication or record-creation dates. The tight routes use the shorter window plus trial clues. The untimed query tests only known linked PubMed IDs, not unknown studies. AF uses deliberately looser trial clues than the separate 51-result AF pilot, without that pilot's additional strategy clause. Both remain reproducible, neither is an eligibility filter. Finerenone's initial query raised a PubMed alias warning; unchanged sets verified after removing the unrecognized alias. TB's prior review reported an end month rather than a day; July 1 is an explicitly conservative diagnostic delimiter, not a verified final search date. None of the cited prior reviews is assumed to cover our complete PICO.

**M-TEER finding:** The initial concept query missed the 2018 MITRA-FR report (PMID 30145927) and its two-year report (31476260), even when tested without date/design limits. Adding the older percutaneous repair/valve repair and MITRA-FR terms recovered both known reports. This is a development probe on known positives, not a full rerun, sensitivity estimate, or an excuse to remove the original search.

**Next independent work:** use the narrower set for triage only; verify broad-only and seed-only samples against protocol; keep separate adjudication and per-route records, including registration-only and direct-full-text checks. In TB, preserve linked arms and interim/final reports; in vivax, keep the earlier IPD review's narrower primaquine scope separate from tafenoquine; in finerenone, assess overlapping FIDELITY reports and keep distinct CKD/HF populations separate. No RAISE compliance or sub-hour workflow claim.

Inputs: [five-review route snapshot](https://github.com/mahmood726-cyber/e156-ecosystem-starter/blob/e1756ef6acdfe7d374695192275f30e04f0afbb4/docs/scheduled-research/2026-12-17/psx-protected-search-routing/base-routes.json), SHA-256 recorded in JSON. Exact executed queries, returned ID lists, canonical PubMed translations and response digest are in the JSON files. The invocation records current-live outputs; later database contents can change. The date range in the runner is deliberately a December 17 replay cutoff.

```sh
python retrieval_checks.py ../psx-protected-search-routing/base-routes.json
python mteer_alias_rescue.py ../psx-protected-search-routing/base-routes.json
```
