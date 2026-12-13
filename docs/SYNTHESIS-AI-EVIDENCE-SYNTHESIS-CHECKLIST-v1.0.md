# Synthesis — AI evidence-synthesis validation checklist v1.0

**Release:** 13 December 2026 · Experimental study-type extension to Synthesis v1.3 · MIT (see repository licence).
**Scope:** AI-assisted or automated systematic review, screening, extraction, risk-of-bias assessment, GRADE, pairwise/network meta-analysis, benchmark/reference datasets, validation papers and product claims. Applies equally to commercial, academic and Synthesis's own systems. This is a candidate checklist, not a certification, regulatory standard or independently validated accuracy instrument.

Use alongside the [six core and 27 detailed general checks](SYNTHESIS-HUMAN-CHECKLIST.md), not instead of them. Preserve the [methods guide](SYNTHESIS-METHODS.md) and [response-review procedure](SYNTHESIS-RESPONSE-REVIEW.md). Respect source access permissions, confidentiality and contact restrictions. Do not upload restricted material without permission.

## How to apply

Define the tool version, evaluation cohort, intended use, human supervision, primary outcomes, reference standard and audit scope before reviewing. Record Pass / Review needed / Insufficient evidence / N/A for each applicable check with a source locator. Pass is limited to the material tested. Unavailable sources are Insufficient evidence, not N/A. N/A requires a reason. Record correct results and abstentions as well as discrepancies; never target a fixed number of errors.

Three distinct verification levels:
- L1: reporting/internal consistency and source-supported claims.
- L2: independent primary-source verification of individual benchmark labels or extracted fields.
- L3: executed reproduction of analysis, ideally including end-to-end tool output on a fixed dataset. Distinguish rerunning supplied code from independently implementing the method and from a fresh tool run.

Do not claim L2 or L3 from reading a paper alone. Each check can be assigned its own level. Save exact versions, inputs, commands, environment, outputs and authorized source crops where available.

## A. Benchmark integrity and dataset versioning

| ID | Check |
|---|---|
| A01 | Reconcile paper, abstract, supplement, repository, dataset card and live dashboard versions, dates, sample counts, split sizes, metrics and model identifiers. Legitimate revisions are not errors. |
| A02 | Reconcile unique articles, review–article links, trial families, records, outcomes, fields, prompts, responses and repeated assessments; do not interchange them. Unique entities cannot exceed corresponding links within an identical cohort. |
| A03 | Trace exclusions, failed parses, inaccessible full texts, missing outputs and eligibility changes through each evaluation denominator. |
| A04 | Check training/development/test separation at trial, article and review-family level, including near duplicates, temporal leakage and pretraining overlap where assessable. Distinguish demonstrated leakage from unassessable contamination risk. |
| A05 | Independently verify a prespecified sample of reference answers against primary sources, including apparently unanimous human/AI answers, negatives, difficult cases and omissions. |
| A06 | Verify that benchmark labels and adjudication rules are versioned, auditable and aligned with the intended clinical outcome or task; record disagreements and uncertain reference answers. |

## B. Search, screening and eligibility

| ID | Check |
|---|---|
| B01 | Match PICO, study design, outcome/timepoint requirements, search dates, database coverage and eligibility criteria to the protocol and actual outputs. |
| B02 | Verify identifiers (PMID/DOI/registry), titles and citations against real records; distinguish explicitly fictional demonstrations from actual outputs. |
| B03 | Check eligible-study recovery against a complete or clearly sampled reference set; account for incomplete positive lists, AI-filtered reference sets and selection bias. |
| B04 | Distinguish retrieval recall, screening recall, inclusion recall and quantitative-synthesis recall; specify K and its definition for recall@K. |
| B05 | Reconstruct screening counts including false positives, false negatives, abstentions, manual rescues and records without definitive decisions. Use eligible records for sensitivity/false-negative rate, not all screened records. |
| B06 | Check stopping thresholds, validation of missed-study risk, workload savings, update-search coverage and handling of duplicate reports or trial families. Distinguish prospective testing from simulations. |

## C. Numerical extraction and source fidelity

| ID | Check |
|---|---|
| C01 | Verify extracted events, denominators, means, SD/SE, effect estimates, CIs, units, treatment direction and timepoints against original RCT papers, supplements or registries. |
| C02 | Verify that the correct arm, population, analysis set, endpoint and data cutoff are linked to each value; distinguish randomized, treated, observed and analysed participants. |
| C03 | Flag inferred or imputed quantities separately. Do not assume equal arm sizes from total enrolment or infer outcome denominators without evidence. Check assumptions and sensitivity. |
| C04 | Include absent information, omissions, unsupported answers and partial matches in explicitly defined denominators. Distinguish no hallucination from correct and complete extraction. |
| C05 | Compare AI-provided source quotations and locators with the exact original passage/table cell; verify crop context, row/column headings and footnotes. Source links alone do not prove correctness. |
| C06 | Check all outcome-specific inputs used in pooling, not merely descriptive fields; report field-, outcome-, study- and review-level errors separately when feasible. |
| C07 | Test shared errors across models and human reviewers; independently adjudicate a random subset of agreements and disagreements, blinded to extractor identity where feasible. |

## D. Statistical reproduction and clinical impact

| ID | Check |
|---|---|
| D01 | Independently recompute study effects and variances with the specified estimator, scale, adjustment, continuity correction, arm handling and missing-data rules. |
| D02 | Independently reproduce pooled point estimates, CIs, weights, heterogeneity and prediction intervals when applicable; compare fixed/random-effects choices, heterogeneity estimators and interval methods. |
| D03 | Check multi-arm dependence, shared comparators, repeated outcomes, overlapping populations, zero events and unit-of-analysis issues. For NMA, examine node definitions, transitivity and consistency. |
| D04 | Check survival estimates, KM reconstruction and censoring where relevant; distinguish HR, risk ratio and odds ratio and their assumptions. |
| D05 | Run matched-evidence comparisons first: same studies, extracted inputs and statistical settings. Separately quantify effects of search/eligibility changes and extraction/calculation errors. |
| D06 | Quantify effects of verified corrections on pooled effects, precision, heterogeneity, prediction intervals, conclusions and clinical thresholds; report uncertainty and do not assume a change in significance means an error or clinical change. |
| D07 | Investigate data-dependent selection, mathematical coupling, observed-effect power, multiplicity and other statistical artefacts where relevant. Test plausible benign explanations and disclose assumptions. |

## E. Validation metrics and uncertainty

| ID | Check |
|---|---|
| E01 | Recompute confusion matrices and accuracy, sensitivity, specificity, PPV, NPV, precision, recall and F1 from stated counts; specify positive class and unit. |
| E02 | Distinguish ordinary accuracy from adjusted accuracy, acceptability, workload metrics or custom loss functions. Report conventional metrics alongside custom metrics when reconstructible. |
| E03 | Verify relative percentage change versus absolute percentage-point difference, means versus maxima, macro versus micro averaging, weighted versus unweighted estimates and range claims. |
| E04 | Reconcile partial-match credit (TP/FP/FN/TN or graded scoring) between protocol, paper, poster, code and product documentation; recompute where possible. |
| E05 | Check CI endpoints, order, scale, containment where expected, boundary handling and computation method. An interval outside a natural bound may reflect an explicitly chosen approximation rather than arithmetic error. |
| E06 | Account for repeated prompts, multiple fields per study, paired model comparisons, clustered observations, adjudication and uncertainty in reference labels. |
| E07 | Report failure modes, abstentions, missingness, subgroup performance and clinical-outcome-specific accuracy; avoid claiming autonomous reliability from a high aggregate score. |

## F. Human versus AI comparisons, time and cost

| ID | Check |
|---|---|
| F01 | Compare identical tasks, scoring units, evidence access, eligibility criteria and reference standards. Keyword precision is not human study-screening sensitivity. |
| F02 | Distinguish standalone AI, AI-assisted humans, multiple models and fully manual workflows; attribute results only to the actual evaluated system. |
| F03 | Verify human benchmark citations against completed studies rather than protocols or unrelated metrics; check that the cited source supports the claim. |
| F04 | Recalculate person-hours, costs and percentage savings with reviewer counts, hourly rates, AI costs, setup, verification, adjudication and failed runs; separate elapsed time and person-time. |
| F05 | Check randomisation or allocation claims, blinding, reviewer expertise, learning effects, paired designs and fairness of the comparison. |
| F06 | Distinguish measured performance from adjusted, extrapolated or simulated performance; qualify superiority/noninferiority claims unless supported by comparable evidence and appropriate uncertainty. |

## G. Bias, independence and benchmark governance

| ID | Check |
|---|---|
| G01 | Describe developer roles, funding, affiliations, evaluator independence, competing interests and involvement of Synthesis itself; affiliation alone does not invalidate a study. |
| G02 | Verify LLM-judge prompts, calibration sets, human adjudication, holdout independence and agreement measures. Report fully human-adjudicated subsets separately where available. |
| G03 | Verify risk-of-bias and certainty rules against the exact standard/version (e.g., RoB 2, AMSTAR 2, GRADE); distinguish reporting deviations from demonstrated software implementation errors. |
| G04 | Test robustness across model versions, prompt variants, seeds, languages, domains, access conditions and difficult cases; report scope rather than generalising beyond evaluation. |
| G05 | Check that model identity, parameter claims, version and date are supported by official documentation; distinguish total from active parameters and proprietary unknowns. |
| G06 | Verify availability, permissions, dataset provenance, consent/ethics where applicable and reproducibility commitments; record access blockers rather than inferring findings. |

## H. Reporting, reproduction and correction

| ID | Check |
|---|---|
| H01 | Reconcile abstract, results, tables, figures, supplements, code, posters and marketing summaries; qualify claims beyond the evidence. |
| H02 | Record specific evidence for each concern: exact location, version/date, primary source, observed and expected values, worked calculation and uncertainty. |
| H03 | Independently challenge each potential discrepancy: alternative denominators, rounding, revised versions, subgroup vs overall results, distinct estimands, legitimate methods and strongest benign explanation. |
| H04 | Check prior correspondence, corrections and author responses; classify each point separately and avoid duplicate or unwanted contact. No automated author contact. |
| H05 | After a correction, rerun affected checks, including nearby unaffected controls and every downstream occurrence; distinguish author acknowledgement, confirmation and verified published correction. |
| H06 | Report the denominator of checks attempted, passed, flagged, held, reconciled and not applicable, review coverage, sample design and actual verification level; do not describe partial audits as comprehensive. |

## Reporting record (one per claim)

Use the general checklist review record plus:
- Tool / model / version / prompt / date:
- Benchmark version / split / record ID / unit of analysis:
- Task / human involvement / reference standard:
- Check ID and L1/L2/L3 actually achieved:
- Exact reported claim and locator:
- Primary source and authorized source evidence:
- Observed numerator / denominator / metric or original vs extracted value:
- Calculation or reproducible command, raw output and assumptions:
- Alternative explanation tested / remaining uncertainty:
- Result: Pass / Review needed / Insufficient evidence / N/A:
- Evidence maturity: SCREENED / SOURCE_BACKED / REPRODUCED / INDEPENDENTLY_ADJUDICATED:
- Source-support: SUPPORTED / CONTRADICTED / OVERGENERALIZED / UNSUPPORTED_CITATION / SOURCE_UNAVAILABLE / NOT_ENOUGH_INFO:
- Disposition: FLAG / RECONCILED / DISCUSSION / HOLD / NO_FLAG:
- Impact: display only / numerical result / interpretation or conclusion / undetermined:
- Software implementation verified? yes / no / not applicable:
- Correspondence and subsequent point-level disposition:

### Worked illustrative checks (synthetic, not claims about named tools)

1. 22 missed eligible studies among 103 eligible records and 989 total records: conventional FNR = 22/103 = 21.36%; 22/989 = 2.22% of all records. Both calculations are valid with different labels (B05, E01).
2. Accuracy increases from 52% to 65%: 13 percentage points or 25% relative increase (E03).
3. 156 extraction tasks × 3 hours × $20/hour = $9,360 under those assumptions; a different cost may include additional staff or tasks (F04).
4. A tool reproduces a published pooled estimate despite incorrect individual event counts: do not conclude extraction accuracy; independently check inputs and replicate the effect of corrections (C01, D02, D06).
5. A benchmark reports 400 reviews averaging 15 positive article links, but 7,000 unique positive articles: reconcile cohort/version and counting units before alleging a discrepancy (A02).
6. An evaluation has one critical AMSTAR 2 flaw and reports moderate confidence: check the standard's classification, whether a modification was declared and whether the actual implementation follows it (G03).

## Validation plan for this extension

Preregister a representative, versioned set of AI validation papers, benchmark records and tool outputs. Include negative controls, naturally occurring errors and separately labelled seeded challenges; avoid only sampling known mistakes. Have at least two independent reviewers assess a subset blinded to tool and prior flags where feasible, with independent adjudication against original sources. Measure precision, sensitivity where reference truth is ascertainable, abstention, coverage, time, inter-reviewer agreement, severity and downstream impact with appropriate uncertainty. Report results for each verification level and audit Synthesis using the same rules. No prospective independent validation of this extension has yet been completed.

## Version history

- v1.0 (2026-12-13): initial AI evidence-synthesis study-type module, 51 detailed checks in eight domains. Retains v1.3 general checklist and evidence/disposition vocabulary; no change to the core methodology or software version.
