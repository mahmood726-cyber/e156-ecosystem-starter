# Synthesis — revision and source-to-result integrity checks (24 December 2026)

**Experimental checklist supplement.** Use alongside the [human checklist](SYNTHESIS-HUMAN-CHECKLIST.md), especially MA02, MA03, MA07, MA10, MA13, MA15 and detailed check 17, and the revision sweep. These questions arose from feedback on evidence reviews. The questions and examples are not a validated detection instrument, a claim of peer review or a new automated detector. All examples below are fictional.

Record Pass / Review needed / Insufficient evidence / N/A for each specific check, with exact source and output locators. A mismatch is a question until the explanation is verified. Preserve independent reviewer decisions; show original or rights-cleared highlighted source evidence beside the proposal, use an explicitly identified structured registry source where appropriate, and do not use a transcription as if it were an original screenshot.

## Six fast, additional checks

| ID | Ask this | Keep as evidence |
|---|---|---|
| REV-01 | Does each outcome/timepoint/contrast count a participant cohort once, even when two different articles have different follow-up dates? | Stable adjudicated trial and cohort IDs, report IDs, exact recruitment dates/arms, participant counts, intervention, outcome, follow-up, source and mapping to every analysis; reconcile the headline participant total on its declared population. Preserve later reports for appropriate outcomes. Matching demographics alone warrants review, not automatic merge. If overlap is unknown, HOLD. |
| REV-02 | Did the value travel with its own row and column labels during sorting, copying, ranking or export? | Compare immutable source-linked keys (trial/cohort ID, arm or directional contrast, outcome, timepoint, analysis population, statistic, units) across extraction, model input, table and rendered proof. For mean and SD, preserve each separately. Check missing versus zero, missing/duplicate keys and orientation. Reordering intact keyed rows is fine; a plausible value attached to a different key is not a match. |
| REV-03 | Does a league-table cell actually represent the row-vs-column treatment effect, model and outcome printed beside it? | Save exact row/column IDs and meaning of both triangles, effect measure and axis/benefit direction. For a verified reciprocal comparison from the same model and contrast, reversing a ratio uses 1/estimate and swaps the inverted endpoints; a difference negates the estimate and reverses endpoints. Do not invert unrelated direct versus network estimates or different analysis models. Check a row/column permutation against the original label-keyed output. |
| REV-04 | Does the numerical interval support the precise significance claim? | Identify effect scale, null (1 for unlogged ratios, 0 for differences/log ratios), confidence/credible interval type and level, pre-specified test, sidedness and multiplicity. Compare same-analysis values across abstract, results, forest and certainty table. Check missing signs and containment, then actual bounds and P value; rounding or another model may explain differences. An interval spanning the null does not substantiate two-sided significance at the corresponding unadjusted level for a test with matching inversion. A discrepancy is not a clinical equivalence claim. |
| REV-05 | Is a revised analysis actually like-for-like, and is the *whole* claimed ranking unchanged? | Record prior and revised exact data membership, estimand, outcome/timepoint, model specification, effect measure, variance/heterogeneity and CI method, software/options, comparison list and all rank scores, benefit orientation and tie/rounding policy. Distinguish stable top rank, stable significance at a specified threshold, unchanged complete order and unchanged numerical estimates. A model-label mismatch is a separate unresolved question; do not attribute all changes to data correction until replay verifies both models. |
| REV-06 | Has the team checked how network inconsistency is identified, rather than interpreting a non-significant P value or a rank as proof? | Document network designs and shared-arm covariance, clinically plausible transitivity, exact global and local test and degrees of freedom, estimability, uncertainty and heterogeneity assumptions. If a direct/indirect split cannot be identified, say not testable, not consistent. Few studies may yield low-power tests; no detectable inconsistency is not proof of transitivity or agreement. Present relative effect estimates and uncertainty alongside ranks. |

## Synthetic worked checks (not clinical data)

| Example | Before / after or observed sources | Expected check outcome |
|---|---|---|
| A: different papers, same trial | Record R1 (cohort C1, 40 randomized, early endpoint); R2 (same 40, later report mentioning early endpoint); outcome-synthesis input contains both early values as independent. | REV-01: Review needed; link both reports to C1, retain both reports, select the early source or account for dependence. If R2 instead contributes a distinct late endpoint to a separate analysis, do not flag it as independent duplication of the early estimate. |
| B: row drift | Source keys A/B/C have means 11/22/33; exported A/B/C 33/11/22. All values remain present. A clean row sort C/B/A carries values 33/22/11. | REV-02: three mismatching keys in the first version; zero for the clean sort. Do not check merely sorted value sets. |
| C: directional comparison | Same-model A:B ratio 2.00 [1.20, 3.00]; reversed B:A should be 0.50 [0.3333, 0.8333] before rounding. The published reverse row shows 2.00 [1.20, 3.00]. | REV-03: review the direction, comparison identity and model; do not automatically replace an estimate from an unrelated triangle. |
| D: null boundary | Ratio 1.60, two-sided 95% CI [0.80, 3.20], sentence calls it significantly greater at the matched unadjusted 5% level. | REV-04: claim/interval conflict; confirm unrounded original output and actual test first. No proof of equivalence. |
| E: same top, different order | Ranking scores before: A .90, B .60, C .40, D .10; revised: A .90, C .60, B .40, D .10. Prior analysis labelled inconsistency, revised consistency. | REV-05: A remains highest but B/C change places; model identity needs reconciliation. Do not report complete rank stability or assume a like-for-like replay. |
| F: no testable loop | Two independent designs AB and BC; there is no separate evidence path comparing any edge with its direct estimate. | REV-06: no identified direct-versus-indirect split in this simple network. A missing P value is not evidence of consistency. |

## Log the revision outcome, not just an author's reassurance

| Claim ID | Outcome / contrast / timepoint / population | Source and report/cohort IDs | Before and after model and inputs | Numerical change | Interpretation, significance and full-rank change | Exact source/reply attachment location | Evidence status / pending check |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

- Check every original question and read the actual reply attachment; preserve earlier and revised versions separately. A corrected display can change without changing underlying data; model reruns require exact inputs and executable settings or remain author-reported, not independently reproduced.
- For a corrected confidence interval, separate verified numerical change from its interpretation; for overlapping trials, independently reconcile each affected outcome's study set and total. Do not subtract a cohort from unrelated analyses.
- Use the [response review procedure](SYNTHESIS-RESPONSE-REVIEW.md). Record author-confirmed issue, supplied author rerun, editor contacted, verified published correction and independent reproduction separately. None implies another.
- A scientific clarification is unconditional. Any later collaboration invitation is voluntary and separate from the correction process.

## Methodological anchors

- Cochrane Handbook [chapter 4: selecting studies](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04) and [chapter 5: collecting data](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05).
- Cochrane Handbook [chapter 11: network meta-analysis](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-11) and [chapter 15: interpreting results](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15).
- Higgins et al., design-by-treatment inconsistency: [doi:10.1002/jrsm.1044](https://doi.org/10.1002/jrsm.1044). Balduzzi et al., netmeta implementation: [doi:10.18637/jss.v106.i02](https://doi.org/10.18637/jss.v106.i02).

The specific check IDs and synthetic examples are Synthesis proposals informed by methodological guidance; they are not claims that the cited sources endorse or validate this checklist.
