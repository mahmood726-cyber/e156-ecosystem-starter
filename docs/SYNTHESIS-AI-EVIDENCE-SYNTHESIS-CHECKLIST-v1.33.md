# Synthesis — AI evidence-synthesis validation checklist v1.33

**Release:** 15 December 2026 · Supersedes [v1.32](SYNTHESIS-AI-EVIDENCE-SYNTHESIS-CHECKLIST-v1.32.md) for new AI validation audits · Experimental study-type extension to Synthesis v1.3 · MIT (see repository licence).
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
| A07 | Freeze a manifest of data, code, prompts, model/build identifiers, source retrieval dates and split hashes before evaluation. Report mutable APIs and unavailable artefacts explicitly. |
| A08 | Prespecify the sampling frame, sample size, sampling probabilities, strata and stopping rule. Separate randomly sampled estimates from targeted error-finding and convenience samples. |
| A09 | Verify the benchmark's stated positive-reference count and total sample across configurations; record any model-dependent exclusions or aggregation before comparing performance. |

## B. Search, screening and eligibility

| ID | Check |
|---|---|
| B01 | Match PICO, study design, outcome/timepoint requirements, search dates, database coverage and eligibility criteria to the protocol and actual outputs. |
| B02 | Verify identifiers (PMID/DOI/registry), titles and citations against real records; distinguish explicitly fictional demonstrations from actual outputs. |
| B03 | Check eligible-study recovery against a complete or clearly sampled reference set; account for incomplete positive lists, AI-filtered reference sets and selection bias. |
| B04 | Distinguish retrieval recall, screening recall, inclusion recall and quantitative-synthesis recall; specify K and its definition for recall@K. |
| B05 | Reconstruct screening counts including false positives, false negatives, abstentions, manual rescues and records without definitive decisions. Use eligible records for sensitivity/false-negative rate, not all screened records. |
| B06 | Check stopping thresholds, validation of missed-study risk, workload savings, update-search coverage and handling of duplicate reports or trial families. Distinguish prospective testing from simulations. |
| B07 | Reconcile end-to-end record flow from retrieval to pooling, including de-duplication, unavailable records, abstentions, human rescue and outcome-level exclusions. Count eligible studies missed before screening separately from screening misses. |
| B08 | When claiming a maximum acceptable miss rate, report one-sided uncertainty at the correct independent unit; zero observed misses in a small or selected sample does not establish near-perfect sensitivity. |
| B09 | Distinguish exclusion for protocol-defined eligibility from quality or statistical-significance filtering; evaluate the risk of selecting studies on observed results. |
| B10 | For strictly sequential screening with no rescue, verify that final eligible-study recall cannot exceed earlier-stage recall on the same reference-positive population. Report reference-assisted reintroduction, manual rescue and stage-controlled full-text evaluations separately. |
| B11 | Audit pre-screening filters and deduplication for lost eligible studies, using an independently adjudicated sample of excluded records. Workload reduction alone does not demonstrate safe filtering. |
| B12 | Reconcile database-only retrieval totals, supplementary-source totals and each PRISMA transition using the corresponding unit (records, reports, studies). Distinguish missing prose detail from an error in the flow diagram. |

| B13 | When multiple screening stopping criteria are recommended, explicitly define and evaluate the deployed policy: first-trigger OR, AND, or one prespecified rule. On identical nondecreasing recall trajectories, first-trigger recall cannot exceed recall under any individual criterion; its failure set contains the union of separate-rule failure sets at matched thresholds and runs. Test the combined policy directly, preserve review/project clusters and per-run versus averaged outcomes, and distinguish rounded operational thresholds from derivation thresholds. Separate conditional logical bounds from observed rerun results. |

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
| C08 | Test numerical transformations explicitly: SD versus SE, change versus final value, percentage versus fraction, rate versus risk, log versus natural scale, and reported versus derived values. Preserve full precision before display rounding. |
| C09 | Test cross-source conflicts and source precedence (registry, supplement, publication, correction); never silently choose a value solely because it improves agreement with the reference synthesis. |
| C10 | Assign a stable study–comparison–population–outcome–timepoint–analysis key to every numerical result and propagate it through extraction, risk-of-bias, synthesis, certainty and reporting. Test for swapped, duplicated or silently dropped keys. |
| C11 | Separate technical source-link validity, reference evidence recovery, semantic support and numerical correctness. Score each separately, including omitted outputs; a retrievable link is not proof of accuracy. |
| C12 | Evaluate numerical agreement after explicit numeric parsing, unit conversion and prespecified absolute or relative tolerances; do not treat fuzzy character similarity as proof of numeric agreement. Distinguish text normalization from changes in numerical magnitude. |

| C13 | Test numeric parsing against signed values, Unicode minus, locale-specific decimal/grouping separators, scientific notation and malformed strings. Require explicit locale/format interpretation and reject unresolved ambiguity rather than silently stripping signs or truncating values; preserve the original token and parsed value. |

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
| D08 | Check forest-plot direction, reference group, benefit/harm labels, interval and significance claims against numeric results; reproduce a known-control analysis before diagnosing the audited tool. |
| D09 | Where feasible, separate study-set, extraction and estimator contributions using fixed inputs and sequential counterfactual analyses. Record interactions and order dependence; do not attribute the whole difference to one stage without evidence. |
| D10 | Reconcile deterministic tool outputs with subsequent generated text, tables and structured files. Detect overwritten calculations, changed judgments and loss of unresolved/missing status at stage transitions. |
| D11 | Before reproducing unadjusted binary effects, verify the four cells, arm order, analyzed denominators and definition of the event. Match continuity correction, double-zero handling, effect measure, and variance estimator explicitly; hold unsupported cases. |
| D12 | Match inverse-variance versus Mantel–Haenszel or other pooling, heterogeneity estimator and CI method before checking pooled ratios, weights and heterogeneity. Do not infer a software defect from estimator differences. |
| D13 | For explicitly reversed comparisons, transform ratios and both confidence limits as (1/effect, 1/upper, 1/lower). Compare unrounded values against reported rounding intervals; verify orientation and benefit/harm labels independently. |
| D14 | For Mantel–Haenszel common-effect odds ratios, reproduce the stratified numerator, denominator, variance method and zero-cell policy. Distinguish strata contributing no information from strata excluded by an arbitrary continuity correction. Hold nonfinite pooled ratios. |
| D15 | For REML, verify the restricted-likelihood objective, variance constraints, boundary solutions, convergence and numerical search; compare against a trusted implementation on matched inputs. A finite numerical result is not evidence of global convergence. |
| D16 | Distinguish conventional Wald intervals, Hartung–Knapp intervals and modified Hartung–Knapp variants; verify degrees of freedom, residual scale, any variance floor and the exact prediction-interval method. Do not silently interchange confidence and prediction intervals. |
| D17 | Stress-test numerical routines across small and large study sets, unequal variances, boundary heterogeneity and diverse effect sizes. Preserve seeds, tolerances, dependency versions, exceptions, and all tested cases, not only agreements. Distinguish alternative algorithms for the same objective from independent external package validation. |

| D18 | Verify that extraction and source-verification errors cannot silently become analysis-ready inputs. Keep unresolved/error rows in an audit export, but gate eligibility for effect-size calculation and pooling separately; check count integrality, nonnegative counts, positive denominators, finite values, and events no greater than denominators before transformations. Test selection precedence across competing records, preserve estimand distinctions, and handle invalid inputs explicitly without aborting unrelated valid rows. |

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
| E08 | Report coverage and conditional performance jointly; specify whether abstentions are routed to humans, excluded, or scored as misses. For unequal strata report weighting and distinguish pooled from review-level estimates. |
| E09 | Check that confidence intervals and tests support performance thresholds and superiority/noninferiority claims; distinguish point estimates from lower confidence bounds and planned from post-hoc thresholds. |
| E10 | For conventional pooled classification metrics, enumerate feasible integer confusion matrices within stated rounding intervals and known sample/positive counts; report zero, one or multiple solutions. Do not assume pooled metrics when macro averaging or variable cohorts are documented. |
| E11 | Check the direction of comparisons in prose against each metric and comparator in tables; gains in F1 or precision may coexist with reduced recall. |
| E12 | Recompute precision and false-positive or unsupported-output rates separately from reference hit rate. Recall alone cannot establish reduction of hallucinations or unsupported additions. |
| E13 | For paired model decisions on identical records, use paired comparisons or appropriate cluster-aware resampling; do not treat model outcomes as independent samples without justification. Preserve record-level discordances. |
| E14 | Reconcile multiclass-to-binary label mappings, including uncertain/maybe labels, with original and adjudicated reference counts. Report metrics before and after adjudication separately. |
| E15 | Do not infer recall from precision or infer safety from high negative predictive value without prevalence and error counts. Report both false-negative and false-positive burdens. |
| E16 | Reconcile workload reduction defined as the fraction classified negative with sensitivity, specificity and reference prevalence: WR = (1−prevalence) × specificity + prevalence × (1−sensitivity). Check rounding, common cohorts and aggregation; distinguish this from workload saved at a target recall. |
| E17 | Distinguish the raw unscreened fraction from random-sampling-adjusted work saved over sampling (WSS). At a fixed 95% recall target, conventional adjusted WSS subtracts 0.05 from raw savings. Record the precise definition, target and actual recall before comparing tools. |
| E18 | Reconcile workload fractions with screened counts, cohort sizes, rounding and aggregation across repeated runs. For ranked screening, the number screened must be at least the number of eligible records needed to meet the stated recall target. |
| E19 | Distinguish the number of outcomes returned from correctly matched unique reference outcomes. Establish outcome identity and matching rules before measuring recall; duplicate or unsupported outputs cannot count as true positives. |
| E20 | In multistage screening, distinguish reference labels for intermediate human screening decisions from final study eligibility. Reconcile stage-specific evaluation cohorts in abstract, text and flow diagram; report whether performance is conditional on records advanced to that stage. |
| E21 | Check threshold-dependent and ensemble performance claims against every relevant threshold and review cohort. Perfect sensitivity at selected thresholds does not establish perfect sensitivity for all thresholds. Verify ranges and exceptions in abstract summaries. |
| E22 | Distinguish conventional accuracy from balanced accuracy; when the latter is defined as the arithmetic mean of sensitivity and specificity, reconcile all three metrics under their stated rounding precision. The identity also holds across identically weighted means of the same complete cases; investigate differing weights, missingness, cohorts or definitions before flagging. |
| E23 | Verify set overlap using the stated denominator: for Jaccard overlap the union is A+B−intersection, not the larger set. Check feasible intersection bounds given the common universe. Distinguish Jaccard from overlap coefficient, agreement, and chance-corrected agreement. |
| E24 | Reconcile complementary rates (e.g., sensitivity and false-negative rate) only if their denominators, cohort and weighting agree. Report missed eligible records per eligible record separately from misses per all records. |
| E25 | Verify each printed metric equation against its name, prose definition and, if accessible, actual implementation. Specifically distinguish specificity TN/(TN+FP) from negative predictive value TN/(TN+FN), and F1 (harmonic mean of precision and recall) from the harmonic mean of sensitivity and specificity. |
| E26 | For one-to-one matching of unique extracted and reference units, reconcile matched, omitted and unmatched output counts. Pooled precision = matched/extracted, recall = matched/reference and F1 = 2×matched/(reference+extracted). Do not assume a true-negative universe or apply this identity to many-to-one or partial-credit scoring. |
| E27 | For macro-averaged conventional F1, do not equate mean F1 to the harmonic mean of mean precision and recall. With identical units, nonnegative normalized weights and consistent handling of undefined scores, the mean F1 cannot exceed the harmonic mean of mean precision and recall (concavity), and cannot be below max(0, mean precision + mean recall − 1). Propagate rounding and treat a compatible bound as necessary, not sufficient. |
| E28 | Contextualize ordinary classification accuracy against include-all and exclude-all baselines on the same reference cohort. For binary prevalence-adjusted bias-adjusted kappa (PABAK), verify the identity 2×observed agreement−1; do not treat it as independent corroboration of accuracy. Compare recall and other class-sensitive metrics before interpreting performance under imbalance. |

| E29 | Verify that the uncertainty estimator targets the same per-observation loss as the reported point estimate. For mean absolute error, use absolute residuals rather than signed residuals for the empirical variance; distinguish mean signed error, MAE and mean squared error. Check finite paired observations, degrees-of-freedom convention and cluster dependence. Test equal-magnitude opposite-sign residuals, unequal magnitudes and missing pairs; confirm whether the reviewed code version generated published results before alleging a paper-level error. |

| E30 | For rank-based multi-method comparisons, reconstruct the block-by-method input matrix and tied ranks. A single ensemble output reused across several component-model blocks is not independent replication; identify shared predictions, references, and study clusters. Reproduce the published statistic before testing alternative block definitions or appropriate cluster-aware resampling. Treat sensitivity to alternative aggregation as exploratory, not a corrected inferential result. |

| E31 | Distinguish the model's emitted final answer from an evaluator-reconstructed answer or repaired response. Freeze raw outputs; report raw exact-answer scores, repair/recovery rates and post-recovery scores separately on the same cohort. Test missing, malformed, explicitly wrong and valid final answers with identical intermediate lists. Check that fallback computation counts all eligible unique items (including mixed numeric-looking and nonnumeric labels), preserves units, and is described in the evaluated workflow. An evaluator rescue may be legitimate but cannot establish intrinsic model answer accuracy. |
| E32 | When staged extraction scores require source attribution or paper-level averaging, test whether the evaluator preserves document IDs at each stage and whether missing IDs can match a known paper. Test identical values assigned to the wrong paper, missing IDs, unequal item counts per paper and duplicated items. Report explicitly whether final-list metrics are pooled over items, macro-averaged over contributing papers, or intentionally independent of source attribution. |

| E33 | Before classification scoring, enforce one decision per expected record key (e.g., review ID plus PMID); reconcile missing, extra, repeated, conflicting and malformed outputs with the frozen reference set. Distinguish conditional metrics on returned decisions from full-cohort performance, record coverage and prespecify abstention/rescue policy. Test empty arrays and partial responses explicitly: an all-correct review indicator must require complete unique coverage, not merely all returned decisions being correct. Test that duplicate correct records cannot inflate recall or accuracy. |

| E34 | Independently reproduce binomial confidence limits at p=0, p=1 and interior values using the declared method. For Wilson score intervals distinguish the observed proportion from the adjusted centre; the radicand uses the observed proportion. The confidence half-width already contains the critical value and must not be substituted for a standard error in a Z test. Check boundary-specific comparisons for inconsistent estimands and use paired exact tests on matched binary decisions when appropriate. Test against a trusted implementation and report rounding, clipping, and multiplicity separately. |

## F. Human versus AI comparisons, time and cost

| ID | Check |
|---|---|
| F01 | Compare identical tasks, scoring units, evidence access, eligibility criteria and reference standards. Keyword precision is not human study-screening sensitivity. |
| F02 | Distinguish standalone AI, AI-assisted humans, multiple models and fully manual workflows; attribute results only to the actual evaluated system. |
| F03 | Verify human benchmark citations against completed studies rather than protocols or unrelated metrics; check that the cited source supports the claim. |
| F04 | Recalculate person-hours, costs and percentage savings with reviewer counts, hourly rates, AI costs, setup, verification, adjudication and failed runs; separate elapsed time and person-time. |
| F05 | Check randomisation or allocation claims, blinding, reviewer expertise, learning effects, paired designs and fairness of the comparison. |
| F06 | Distinguish measured performance from adjusted, extrapolated or simulated performance; qualify superiority/noninferiority claims unless supported by comparable evidence and appropriate uncertainty. |
| F07 | Include human correction, oversight, duplicate review, exception handling, failed runs, ingestion and amortised setup in end-to-end cost/time where applicable; report scope and any omitted components. |

## G. Bias, independence and benchmark governance

| ID | Check |
|---|---|
| G01 | Describe developer roles, funding, affiliations, evaluator independence, competing interests and involvement of Synthesis itself; affiliation alone does not invalidate a study. |
| G02 | Verify LLM-judge prompts, calibration sets, human adjudication, holdout independence and agreement measures. Report fully human-adjudicated subsets separately where available. |
| G03 | Verify risk-of-bias and certainty rules against the exact standard/version (e.g., RoB 2, AMSTAR 2, GRADE); distinguish reporting deviations from demonstrated software implementation errors. |
| G04 | Test robustness across model versions, prompt variants, seeds, languages, domains, access conditions and difficult cases; report scope rather than generalising beyond evaluation. |
| G05 | Check that model identity, parameter claims, version and date are supported by official documentation; distinguish total from active parameters and proprietary unknowns. |
| G06 | Verify availability, permissions, dataset provenance, consent/ethics where applicable and reproducibility commitments; record access blockers rather than inferring findings. |
| G07 | Test changes in evidence availability (abstract-only, full text, supplemental tables, images) using matched cases; report model/provider changes, context truncation and access failures separately from reasoning failures. |
| G08 | Evaluate both stage-controlled performance with frozen correct upstream inputs and actual sequential performance. Distinguish downstream-only pipelines from full retrieval-to-report tests, and identify any unscored stages. |
| G09 | Check whether only selected disagreement categories were re-adjudicated; distinguish verified corrections from unchecked uncertain/excluded cases and assess asymmetric reference-standard review. |
| G10 | For multilingual validation, separate paired original-versus-translated tests on the same records from unpaired comparisons across different language cohorts. Report language-specific reference counts and annotation quality, and avoid attributing cohort differences solely to language. |
| G11 | Reconcile claims of optimal model configurations with all reported comparators and the stated optimization objective. A different selected model may be justified by cost, runtime, stability or another prespecified criterion; do not assume maximization of a single metric. |
| G12 | Evaluate reporting completeness (e.g., PRISMA items) separately from factual and numerical accuracy; agreement between human and AI reporting-quality ratings does not establish correctness of clinical results. |

| G13 | Distinguish blinding an automated judge to extractor identity from using a genuinely different model or independently adjudicated reference. A judge may evaluate its own model family's outputs even when origin labels are withheld; map judge–extractor–ensemble identities, and estimate judge agreement/errors separately by extractor and field type using a human-adjudicated sample with explicit denominators. Do not infer self-preference merely from model overlap. |

## H. Reporting, reproduction and correction

| ID | Check |
|---|---|
| H01 | Reconcile abstract, results, tables, figures, supplements, code, posters and marketing summaries; qualify claims beyond the evidence. |
| H02 | Record specific evidence for each concern: exact location, version/date, primary source, observed and expected values, worked calculation and uncertainty. |
| H03 | Independently challenge each potential discrepancy: alternative denominators, rounding, revised versions, subgroup vs overall results, distinct estimands, legitimate methods and strongest benign explanation. |
| H04 | Check prior correspondence, corrections and author responses; classify each point separately and avoid duplicate or unwanted contact. No automated author contact. |
| H05 | After a correction, rerun affected checks, including nearby unaffected controls and every downstream occurrence; distinguish author acknowledgement, confirmation and verified published correction. |
| H06 | Report the denominator of checks attempted, passed, flagged, held, reconciled and not applicable, review coverage, sample design and actual verification level; do not describe partial audits as comprehensive. |
| H07 | Require independent challenge or second-person review for high-impact outward-facing claims where feasible; otherwise label the review as single-reviewer and explicitly request clarification. Archive withdrawals and corrections as prominently as original flags. |
| H08 | Before contacting authors about inconsistent renderings, compare the authoritative version with the rendered original and distinguish mirror/parser transcription errors from publication errors. |
| H09 | For citations about bias, distinguish differences between study subgroups from changes in pooled estimates after excluding a subgroup; verify direction, estimand and denominator against the cited source. |
| H10 | Preserve the source version, access date, exact location, inspection mode and optional authorized crop fingerprint with each arithmetic check. Distinguish recorded metadata from verified evidence; a fingerprint or compatible calculation alone does not establish correct transcription. |

## Operational audit gates

1. **Scope gate:** freeze the publication/tool versions, access permissions, task, population, primary metric, verification level, and sampling plan. For a focused case audit use an explicitly targeted sample; do not estimate prevalence from it.
2. **Source gate:** verify the exact claim in the rendered source where ambiguity matters. Locate independent primary evidence or record Insufficient evidence. Keep separate IDs for repeated claims and distinct errors.
3. **Calculation gate:** reproduce a known control and the disputed result using transparent inputs. Record the counting unit, formula, rounding tolerance and plausible alternate specifications. Do not compare estimates until their estimands and evidence sets match.
4. **Challenge gate:** test the strongest benign explanation, including source revision, subgroup, different averaging convention, exclusions and legitimate method differences. Seek independent review for potentially consequential findings.
5. **Communication gate:** only communicate supported, actionable observations; distinguish reproducible discrepancy, clarification request, methodological suggestion and verified software defect. Avoid repeated contact, claims of misconduct or unsupported severity. Record any permissions, replies and counterevidence.
6. **Closure gate:** retain correct results and blocked checks, track each issue through correction or reconciliation, and re-run affected analyses. An acknowledgment is not confirmation and a confirmation is not a published correction.

### Minimum quantitative reporting

For binary screening with a complete adjudicated reference, report TP, FP, FN, TN plus abstentions (by eligible/ineligible status) and human-rescued records separately. For definitive decisions, sensitivity = TP/(TP+FN), specificity = TN/(TN+FP), precision = TP/(TP+FP), accuracy = (TP+TN)/(TP+FP+FN+TN), and F1 = 2TP/(2TP+FP+FN). Report undefined denominators as undefined. Report coverage = definitive decisions / all eligible-for-evaluation records, and final workflow sensitivity separately after human escalation. Never mix a conditional classifier score with end-to-end performance.

For field extraction, declare the reference unit, tolerance, exact versus partial match scoring, unsupported additions, omissions, reference missingness and denominator. Retain all attempted items. Report clinically critical numerical fields separately from descriptive metadata and state how ambiguous reference labels were handled.

For a simple independent binomial sample with zero observed misses, the exact one-sided 95% upper bound on the miss probability is 1 - 0.05^(1/n). For example, 0/100 misses gives approximately 2.95%, and at least 299 independent eligible cases with zero misses are needed for an upper bound below 1%. Clustering, selection, imperfect labels and review-level dependence can invalidate this calculation; use appropriate cluster-aware methods or state limitations. This is a planning illustration, not a required universal sample size.

### Evidence matrix for end-to-end reproduction

| Run | Evidence set | Inputs | Estimator | Purpose |
|---|---|---|---|---|
| R0 | Reference | Source-verified | Prespecified | Independent baseline |
| R1 | Reference | AI-extracted | Prespecified | Extraction effect on matched studies |
| R2 | AI-selected | Source-verified | Prespecified | Selection effect, where feasible |
| R3 | AI-selected | AI-extracted | Prespecified | Combined upstream effect |
| R4 | AI-selected | AI-extracted | AI-reported | Full workflow comparison, if executable |

Mark unavailable runs as blocked, document common-support limitations, and report differences with uncertainty. The matrix is diagnostic, not a unique causal decomposition. No clinically important difference threshold should be chosen after observing the results.

### Integer metric consistency test (E10)

Given a fixed N and known P, enumerate TP from 0 to P and FP from 0 to N−P. Derive FN=P−TP and TN=N−P−FP. Recompute each defined metric and accept a candidate only when all values lie within the stated rounding interval (treat exact boundary ties cautiously; check truncation or other rounding if documented). If P is unknown, enumerate plausible P as well or solve constrained integer inequalities. Record every compatible candidate, not just the closest. A zero-solution result is a reporting clarification under the stated assumptions, not proof of fabricated data. Macro-averaged results, cross-validation, missing predictions and varying test populations can legitimately fail this pooled-count test. For recall=100%, test whether the stated precision and accuracy are jointly possible at the known sample size. Report any ambiguity explicitly.

### Cross-stage integrity record (C10, C11, D10, G08)

For each audited result save its stable identity key, source anchor, value/units, extraction status, human adjudication status, analysis input, deterministic output, downstream risk-of-bias/certainty judgments and final reporting locator. At each boundary compare identity, value and status; record additions, omissions, duplicated keys, overrides and intentional changes with justification. Treat a numerically correct value attached to a different timepoint as incorrect for the target result. Keep a distinct count of technically accessible citations and citations that actually support the claim. Report stage-specific and sequential evaluation scores separately.

### Sequential screening and adjudication ledger (B10, E14, G09)

For every record keep the initial independent reference label, uncertainty/maybe status, model decision at each stage, route into the next stage (ordinary pass, human rescue, reference-assisted reintroduction or stage-controlled evaluation), adjudication status and final reference label. Report initial and final confusion matrices on clearly defined cohorts; do not substitute selected adjudicated labels into an otherwise unchanged denominator without recording the update. For a strict sequential workflow, the set of eligible records recovered at the last stage is a subset of those recovered at each preceding stage. Compute final sensitivity from the original eligible cohort, not only from records reaching the final stage. If record-level pairing is available, report discordance counts and use an appropriate paired comparison, with review-level clustering accounted for when relevant.

### Optional executable screening benchmark checker

The [dependency-free JavaScript checker](../tools/synthesis-ai-benchmark-checker.mjs) implements E10, E16, E17 and E18 for a fixed cohort with conventional pooled binary metrics rounded to nearest. In a Node.js environment from the repository root:

```js
import {selfTest, workloadCheck, enumerateMatrices} from "./tools/synthesis-ai-benchmark-checker.mjs";
console.log(selfTest());
console.log(workloadCheck(2911, 91, "0.939", "0.888", "0.847"));
console.log(enumerateMatrices(182, 69, {accuracy:"0.808", precision:"0.707", sensitivity:"0.841", f1:"0.768"}));
```

Inputs are decimal fractions as strings, retaining reported precision. Reported rounding intervals are conservatively inclusive; undefined ratios do not match finite reported metrics. The workload test uses interval propagation, and matrix enumeration reports compatible counts, a capped example list, and an explicit search-limit hold. Compatibility does not prove data accuracy. Incompatibility is conditional on the pooled-cohort and rounding assumptions; do not apply directly to unweighted means across folds or variable cohorts. The twelve embedded self-tests are development checks, not independent validation or CI certification.

### Ranked screening metrics (E17–E18)

For a fixed dataset with N records, P eligible records and S screened records, raw workload savings = 1 − S/N. At a prespecified recall target R, the conventional random-sampling-adjusted WSS@R = raw savings − (1 − R). Some publications explicitly define WSS differently; a different definition is not by itself a calculation error, but cross-tool comparisons require harmonization. Check that the observed recall reaches R. The maximum raw saving at that target is 1 − ceil(R × P)/N under perfect ranking. Record any batch-size constraints and model-training labels counted in S. For averages across runs, use a continuous rounding interval rather than requiring a single integer count.

The executable checker now exports `screeningSavings(n,p,screened,found,targetRecall)` and `screenedCountInterval(n,rawSavings)`. The latter takes the reported decimal fraction as a string. The former reports actual recall and whether the target is achieved; an adjusted score below target must not be presented as achieved WSS at that target.

Reference for conventional adjusted WSS: https://pmc.ncbi.nlm.nih.gov/articles/PMC9292892/. Example of an explicitly different definition: Mena et al., 2026, doi:10.1038/s44387-026-00080-8.

### Optional executable binary-effect arithmetic checker (D11–D13)

The [binary-effect checker](../tools/synthesis-binary-effect-checker.mjs) reproduces unadjusted odds and risk ratios and their log-Wald 95% intervals from positive two-arm 2×2 counts, plus inverse-variance common-effect and DerSimonian–Laird random-effects pooling with normal intervals, Q, I², tau² (DL model) and normalized weights. Example in Node.js from the repository root:

```js
import {binaryEffect,pool,compareRatio,reverseRatio,selfTest} from "./tools/synthesis-binary-effect-checker.mjs";
console.log(selfTest());
const rows=[binaryEffect(20,80,40,60,"OR"),binaryEffect(25,75,35,65,"OR")];
console.log(pool(rows,"IV_FIXED"));
```

This is a limited independent arithmetic reference, not a general meta-analysis package. It holds zero-cell cases, mixed measures and unsupported rows rather than inventing corrections. The JavaScript module does not implement adjusted estimates, shared-arm dependence, REML, Hartung–Knapp, Mantel–Haenszel risk ratios or exact confidence intervals. The separate Python reference below implements a limited REML and interval check. The separate Mantel–Haenszel odds-ratio function described below does not use the inverse-variance zero-cell rule. Use only when the target estimand and methods match, with independent source-verified counts. Reversal is explicit; never silently choose the direction that matches a published estimate. The original 16 embedded development tests check known controls and invariants, not independent validation.

### Mantel–Haenszel common odds ratio (D14)

The binary arithmetic module now exports `mantelHaenszelOR(tables)` with independent 2×2 strata in [a,b,c,d] treatment-event, treatment-non-event, control-event, control-non-event order. It uses the Mantel–Haenszel ratio of sums and Robins–Breslow–Greenland asymptotic log variance; no continuity correction is applied. A finite pooled estimate can be obtained even when some individual strata contain zero cells. Strata with no contribution to either sum are counted separately through the informative-strata count. If either pooled sum is zero, the checker returns a hold rather than inventing a finite estimate. It does not reproduce a study-level forest plot or heterogeneity statistics for this estimator.

Four synthetic fixtures (ordinary cells, a single zero cell, a double-zero study, and three heterogeneous strata) were calculated independently using Python statsmodels 0.14.6 `StratifiedTable` with no zero shift. All four pooled odds ratios and all eight confidence interval endpoints matched the JavaScript implementation within absolute tolerance 1e-10. Ten new assertions, including direction reversal and a non-estimable pooled case, bring the binary module to 26 passing development assertions. This is limited cross-package checking of synthetic fixtures, not independent clinical or methodological validation.

Reference: Robins J, Breslow N, Greenland S. Estimators of the Mantel–Haenszel variance consistent in both sparse data and large-strata limiting models. Biometrics. 1986;42:311–323.

### Restricted maximum likelihood and interval choices (D15–D16)

The experimental [Python reference](../tools/synthesis-reml-checker.py) accepts independent study estimates and known positive sampling variances on a common additive scale (for ratios, use the log scale, then back-transform). It uses NumPy and SciPy; its executable development comparison also requires statsmodels.

Run `python tools/synthesis-reml-checker.py` from the repository root. The REML routine minimizes the intercept-only restricted profile negative log likelihood, up to a constant, using a broad log grid, boundary zero and local bounded minimization. The search is numerical and finite; it is not a guarantee of a global minimum, and should be independently checked for ill-conditioned, near-boundary or multimodal cases.

For an explicitly supplied tau-squared, the interval routine computes inverse-variance weights and the common weighted mean; conventional normal Wald CI; t(k−1) Hartung–Knapp CI using q = weighted residual sum of squares/(k−1); and a modified variant using max(1,q). A separate, explicitly labelled classic prediction interval uses t(k−2) and the sum of tau-squared plus conventional mean variance. It is withheld for k<3. Other prediction-interval and modified-HK definitions exist; match them before comparing results. Unmodified HK can degenerate when q=0; do not present a zero-width interval as trustworthy certainty. The routine does not handle dependence, multilevel meta-analysis, estimated within-study variances or uncertainty in tau-squared beyond the declared interval formulas.

Four synthetic REML estimates were checked against independently solved restricted-likelihood score equations (tolerance 1e-6). For the nonnegative DerSimonian–Laird cases, the conditional Wald and HK intervals were also compared with statsmodels 0.14.6 at the same supplied heterogeneity. These checks do not validate REML against metafor or establish clinical accuracy. The sampling and interval invariants are development tests, not independent prospective validation.

### Expanded numerical regression comparison (D17)

The [seeded synthetic stress script](../tools/synthesis-reml-stress.py) generates 300 independent-effect examples (2–50 studies, heterogeneous sampling variances, seed 156) and compares REML profile minimization against a separate score-root search with a denser log grid. A local run of the imported REML and interval functions with the same generated cases gave 300/300 matches at scaled tolerance 1e-6, 44 zero-heterogeneity reference solutions, zero holds, and maximum scaled discrepancy 4.22e-8. On the 261 cases with nonnegative unconstrained DL tau-squared, conditional Wald and unmodified HK intervals agreed with statsmodels at rtol=1e-9, atol=1e-10. The other 39 cases were not eligible for that conditional comparison; statsmodels can return negative unconstrained DL estimates and warnings. Environment: NumPy 2.3.5, SciPy 1.17.0, statsmodels 0.14.6. The committed regression script records counts, discrepancies, and dependency versions and fails if any unexpected hold or mismatch is encountered.

These are synthetic regression comparisons, not independent prospective validation or a comparison of REML with metafor. Both REML approaches share the same likelihood and may miss minima not detected by their finite grids. Real clinical data, adversarial numerical cases, other statistical packages and independent review remain necessary.

### Balanced accuracy reconciliation (E22)

The [screening checker](../tools/synthesis-ai-benchmark-checker.mjs) now exports `balancedAccuracyCheck(sensitivity,specificity,reported)`, accepting decimal fractions as strings and propagating rounding intervals. It also reports balanced accuracy separately from ordinary accuracy in reconstructed confusion matrices. If either reference class is absent, balanced accuracy is undefined in this implementation.

Balanced accuracy = (sensitivity + specificity)/2. Ordinary accuracy instead weights class-specific performance by class prevalence. The balanced-accuracy identity is linear, so averaging over the same cases with identical weights preserves it; this differs from nonlinear measures such as F1. A mismatch is conditional on consistent definitions, missingness, weights and cohort. An example from Adam et al. (doi:10.1017/rsm.2026.10093, Equation 5 and Table 3): sensitivity 72.2% and specificity 66.1% imply balanced accuracy 69.15%, rather than the reported 67.0%. The overall Table 1 result, 61.1%, correctly reconciles with 83.6% and 38.6%. Nine additional development assertions passed when the updated JavaScript module was evaluated, for 21 total screening assertions. This does not independently verify the original prediction data or software.

### Source-linked batch verification (E23)

The [batch checker](../tools/synthesis-benchmark-batch.mjs) accepts manually verified rows with a unique ID, source, locator, check type and input values. It returns all results, including compatible rows and holds. Supported kinds: counts (cells in TP,FP,FN,TN order), matrix feasibility, balanced accuracy, workload and set overlap. Fractions must be decimal strings preserving reported precision. The overlap check is specifically Jaccard: intersection divided by union, with feasible set cardinalities enforced. Example: sets of size 103 and 126 with 94 in common have union 135 and overlap 69.63%, not 94/126. A different explicitly defined overlap coefficient may legitimately differ.

Run from the repository root using Node.js:

```js
import {auditRows,selfTest} from "./tools/synthesis-benchmark-batch.mjs";
console.log(selfTest());
console.log(auditRows([{id:"example",source:"synthetic",locator:"example row",kind:"overlap",n:165,a:103,b:126,intersection:94,reported:"0.746"}]));
```

Seven development assertions passed in the JavaScript execution environment. Five manually transcribed checks from Shin et al. (doi:10.3390/jcm15082830, Sections 3.1–3.2 and Table 2) produced four conditional mismatches and one compatible control. This is not automatic table extraction, independent verification of the authors' raw data, or a prevalence estimate. Review source transcription, definitions, cohorts and alternative explanations before contacting authors.

### Complementary rates and source provenance (E24, H10)

The batch checker accepts `kind:"complement"` with `rate` and `reported` decimal strings. The expected complement is 1−rate, with rounding uncertainty propagated. In Zou et al. (doi:10.1038/s44355-026-00068-w, Results, Topic 2), sensitivity 86% implies a conventional eligible-record false-negative rate of approximately 14%; the reported approximately 1% could instead refer to the proportion of all screened records. Topic 1's 93% and 7% reconcile. Because the published percentages are approximate, the automated check is illustrative and conditional; it does not decide which denominator the authors intended.

Optional per-row evidence metadata includes status (TEXT_INSPECTED, RENDER_INSPECTED, SOURCE_UNAVAILABLE, UNVERIFIED), source version, access date, a one-based page for rendered evidence and optional SHA-256 of an authorized crop. The module validates metadata structure, not the source, crop bytes, transcription, permissions or claims of inspection. Missing evidence metadata remains explicitly NOT_RECORDED. Arithmetic and evidence status are returned separately. Do not publish a flag as a verified finding on the basis of these metadata alone. No automated screenshot extraction is implemented. Seven additional development assertions passed, for 14 batch-module assertions in total.

### Metric-equation consistency (E25)

The batch checker now accepts `kind:"definition"`, a conventional metric name, and arrays of distinct confusion-matrix cell names for the numerator and denominator. It reports the expected formula and any recognized metric matching the transcribed formula. This is deliberately restricted to literal sums of distinct cells; equivalent algebraic forms and unsupported metrics require manual review. In Aigner et al. (doi:10.1186/s13643-026-03199-6), publisher HTML and PMC HTML show the specificity equation as TN/(TN+FN), whereas the prose describes true-negative rate, whose denominator is TN+FP. The printed formula instead matches negative predictive value. The sensitivity equation is a compatible control. The abstract also refers to a harmonic mean of recall and specificity, whereas the methods describe F1 using precision and recall; a separate metric may explain the wording. The implementation was not verified, and no software defect is established.

Six additional development assertions passed, bringing the batch module to 20 assertions. Source equations must be checked visually when rendering is ambiguous. The verifier does not parse formula images or independently verify the transcription.

### Extraction matching and macro-F1 bounds (E26–E27)

The batch verifier now supports `kind:"extraction"` with reference, extracted and matched unique-unit counts, a metric name (precision, recall or f1) and a reported decimal fraction string. It returns both omitted and unmatched output counts. The `kind:"macroF1"` check accepts precision, recall and reported mean F1 as fraction strings; its necessary bounds allow nonlinear averaging without treating every departure from pooled F1 as an error. It reports NOT_RULED_OUT rather than verified compatibility when the bounds overlap. Undefined metrics, differing weights, incomplete observations and nonstandard scoring require separate treatment.

Illustration from Pradhan et al. (doi:10.64898/2026.06.13.26355589, v2, Tables 3 and 5): 189 one-to-one matches, 240 reference units and 225 extracted units imply pooled precision 0.84, recall 0.7875 and F1 378/465. These are conditional on matching units and cohorts; macro averages need not equal these values. The nine additional development assertions passed in the JavaScript execution environment (29 batch assertions in total).

### Sequential specificity and zero-miss uncertainty (B08, B10, E20)

The [batch module](../tools/synthesis-benchmark-batch.mjs) now implements `sequentialMetrics(stages)` and `zeroMissUpper(n,alpha)` and accepts `kind:"sequential"` with an explicitly declared stage, scope (conditional or cumulative), metric and reported fraction. Each stage contains name, total records and reference-positive records. Counts must represent a strict sequential subset under fixed reference labels; increases in positive or negative counts are rejected. Human rescue, reference reintroduction, label changes and duplicated reports require separate tracking. Count checks do not establish record identity or complete reference adjudication.

Worked published example: Trad et al., BMC Medical Research Methodology 25:130 (2025), [Results](https://link.springer.com/article/10.1186/s12874-025-02583-5#Sec9). Their prose gives 14,439 initial records, 3,298 advanced to full text, and 78 final retained records, with 20 reference positives retained throughout. Conditional full-text specificity is 3,220/3,278 = 98.23%, whereas cumulative specificity is 14,361/14,419 = 99.60%. The latter is correct for the whole workflow but not the individual full-text stage. Table 1 in the PMC HTML also lists 3,280 rather than 3,298; author clarification is needed. [Crossmark](https://crossmark.crossref.org/dialog/?doi=10.1186%2Fs12874-025-02583-5) listed the article as current when checked. These are reporting issues rather than verified software defects.

Zero misses among 20 reference-positive records yields an exact one-sided 95% upper bound of 13.91% under independent binomial sampling. This is an uncertainty illustration, not a claim about the true deployment error rate. For clustered studies or selected, imperfect reference samples the bound may not generalize. No new check ID is needed: these functions operationalize the existing B08, B10 and E20 safeguards. All nine new development assertions passed in the JavaScript execution environment, bringing the batch module to 38 assertions.

```js
import {sequentialMetrics,zeroMissUpper} from "./tools/synthesis-benchmark-batch.mjs";
const stages=[{name:"initial",total:14439,positive:20},
              {name:"abstract",total:3298,positive:20},
              {name:"full text",total:78,positive:20}];
console.log(sequentialMetrics(stages));
console.log(zeroMissUpper(20));
```

### Majority-class baseline and PABAK (E28)

The batch verifier supports `kind:"imbalanceContext"` with total records, reference-positive records and correctly classified records. It computes observed accuracy, prevalence, both constant-class baselines, their maximum, the difference from exclude-all accuracy, and the binary PABAK identity. Its status is CONTEXT_ONLY, never a discrepancy flag merely because accuracy falls below a majority-class baseline. Exclude-all screening misses every eligible record; it is a diagnostic comparator, not a recommended screening policy. Other adjusted agreement measures may use different formulas.

Published illustration: Pan et al., JMIR Medical Informatics 2025;13:e76252, doi:10.2196/76252, [Table 2 and Results](https://medinform.jmir.org/2025/1/e76252/). Summing the nine Table 2 rows gives 129 reference positives among 27,982 records. The reported 26,735 correct classifications give accuracy 95.54% and binary PABAK 0.91087. The exclude-all baseline would attain 99.54% accuracy with zero recall. This does not show the actual system is inferior for screening: the paper reports useful recall and class-sensitive measures. It does show why ordinary accuracy alone cannot support superiority across cohorts with different prevalence. The original validation excludes unretrieved reference records and missing abstracts; these baselines apply to the reconstructed evaluated cohort only.

Seven additional development assertions passed in the JavaScript execution environment, bringing the batch module to 45. The arithmetic was performed from the publisher HTML, not a reanalysis of individual prediction records.

### Reconstruction when reference prevalence is unknown (A09, E10)

The batch verifier now accepts `kind:"unknownPrevalence"`, the total record count `n`, exact number of misclassifications `errors`, and a dictionary of reported metrics as decimal fraction strings. It enumerates all feasible confusion matrices under FP+FN=errors and TP+TN=n−errors, retaining complete candidate counts and possible positive-reference counts. An explicit search limit returns HOLD rather than a false incompatibility. A compatible solution does not prove the reconstructed matrix is the actual dataset. A zero-solution result is conditional on common-cohort pooled metrics, exact error counts and conventional rounding.

Worked example: Tao et al., LitAutoScreener, doi:10.34133/hds.0322, [Methods and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12404845/). For 1,133 records and the reported 7, 12 and 13 errors, respectively, the GPT row admits positive-reference counts of 344 or 345, Kimi admits no joint solution, and DeepSeek admits 345. The human review flow states that 182 records advanced to full text; if this is the relevant positive reference, GPT's seven false positives and perfect recall imply precision 182/189=96.30%. Alternative reference labels, rounding or aggregation must be investigated. The publication HTML and indexed PDF text agree, but rendered PDF screenshot retrieval was unavailable. No original model predictions were obtained. Seven new development assertions passed (52 batch assertions in total).

### Prediction-stratified benchmark sampling (A08, E08)

When validation samples are stratified by predicted class, unweighted sample sensitivity, specificity, F1 and accuracy need not estimate the corresponding full-population quantities. If both stratum sizes are known and samples are representative within each stratum, multiply each sampled confusion-matrix cell by its stratum population/sample ratio and compute metrics from the resulting estimated cells. Positive and negative predictive values are invariant to weighting within each predicted stratum. This adjustment is not valid for unknown selection mechanisms or unmatched populations. Report design-aware uncertainty and limitations; an ordinary unweighted bootstrap or McNemar test on a prediction-stratified sample does not automatically generalize to corpus-wide performance.

The batch verifier now accepts `kind:"predictionStratified"`, populationIncluded, populationExcluded and sampled cells in TP,FP,FN,TN order. It reports conditional post-stratified estimates and unweighted metrics with status CONTEXT_ONLY, not an error flag. It rejects empty or infeasible stratum samples and does not compute confidence intervals.

Published example: Dávila-García et al., [JAMIA Open, 2026, ooag210](https://doi.org/10.1093/jamiaopen/ooag210), Figure 1, Table 2 and corpus yield. Stage 3 had 144 predicted includes and 2,572 predicted excludes; the validation sampled 75 from each stratum, with cells [74,1,8,67]. Unweighted sensitivity = 90.24% and F1 = 0.9427. Assuming representative within-stratum samples, weights 1.92 and 34.2933 give estimated TP 142.08, FN 274.35, sensitivity 34.12% and F1 0.5070. These are estimates, not independently verified population counts. The paper discloses stratification and limits corpus-wide inference; the sample results are not themselves arithmetic errors. Eight new development assertions passed in the JavaScript execution environment, bringing the batch module to 60.

### Accuracy deficits and time-saving ranges (E01, E03, F04)

For the same reference cohort, the difference in overall error counts is the difference in false-negative counts plus the difference in false-positive counts. Do not interpret the accuracy deficit as the number of missed eligible studies. The batch module accepts `kind:"errorDifference"` and baseline/comparison confusion matrices in TP,FP,FN,TN order. This is descriptive marginal decomposition; significance testing requires paired record-level information where appropriate.

For screening N records at speeds between h_min and h_max for humans and a_min and a_max for AI (records/hour), the full independent endpoint range of estimated time savings is [N/h_max − N/a_min, N/h_min − N/a_max]. Matching fastest with fastest and slowest with slowest gives scenarios, not necessarily the full range. If rates are paired, constrained, or measured under different workloads, use the justified comparison instead. These bounds are not confidence intervals and exclude any omitted setup, correction or adjudication time. The batch module accepts `kind:"timeSavingBounds"` with n, humanMin, humanMax, aiMin and aiMax. Both functions return CONTEXT_ONLY.

Published example: Davis et al., [Scandinavian Journal of Public Health, 2026](https://doi.org/10.1177/14034948261423410), Tables II–IV and Discussion. The 238-record cohort has 63 eligible articles. Reconstructed matrices for autonomous GPT, assisted GPT and reviewer EH are [49,18,14,157], [55,18,8,157] and [63,2,0,173]. The assistant has 24 more disagreements with the reference than EH, but only eight more false negatives. The 10.08 percentage-point accuracy deficit is therefore not equivalent to a 10.08 percentage-point increase in missed eligible records per all screened records. The published core AI metrics reconcile. With 1,057 records and human and AI speed ranges of 9–31 and 32–44 articles/hour, the reported 10.1–84.4 hours correspond to matched fastest and slowest scenarios (approximately 10.07 and 84.41); the independent endpoint range is 1.07–93.42 hours. Clarification is appropriate if overall bounds were intended. The publisher's HTML was inspected; no record-level predictions or independent tool run were obtained. Nine additional development assertions passed (69 total).

### Correct-value recovery under mutually exclusive extraction-error scoring (C04, E19, E26)

When one output and at most one reference value are expected for each field, distinguish correct values, blank outputs for present reference values, wrong substitutions for present reference values, unsupported outputs for absent fields, and correct abstentions. If wrong substitutions are labelled only as false positives, a formula using correct/(correct+omitted) excludes those unrecovered reference values. It need not measure the fraction of all present reference values recovered correctly.

The batch verifier accepts `kind:"correctValueRecovery"` with correct, omitted and incorrect counts, plus optional substitutionsMin and substitutionsMax. If x of the incorrect nonblank outputs substitute for present reference values, recovery is correct/(correct+omitted+x). The tool reports conditional bounds on the reference count and correct-value recovery, not confidence intervals. It holds cases with no possible reference value, identifies potentially undefined rates, and returns CONTEXT_ONLY for defined bounds. Multiple values, partial credit and many-to-many matching require a different evaluation model.

Published example: Cassell et al., [Frontiers in Artificial Intelligence, 2025](https://doi.org/10.3389/frai.2025.1662202), Section 2 and Table 2. ISLaR 2.0 reports correct/omitted/incorrect counts of 236/6/37 for study text and 201/117/132 for tables. With the stated mutually exclusive scoring and without a breakdown of incorrect outputs into substitutions versus unsupported additions, the broad conditional recovery ranges are 84.59–97.52% and 44.67–63.21%, respectively. These ranges are sensitivity analyses, not verified replacement results; source field identities and actual counts must be established first. The same paper's abstract and full-text screening recalls are 107/119 and 59/65, below the 95% target associated with its WSS label. The reported workload arithmetic can be correct without demonstrating that the target was achieved (E17). No independent tool run was obtained. Eight additional development assertions passed (77 batch assertions total).

### Reviewer-assignment workloads and agreement statistics (F04, E01, E25)

The batch verifier accepts `kind:"reviewerWorkload"` with baselineRecords, baselineReviewers and stages containing name, records and reviewers. It reconciles actual reviewer-record assignments across calibration, discordant screening and additional adjudication. This is not a time or cost estimate: repeated reviews and other activities must be counted separately, and hours require appropriate time data. Negative savings are permitted.

Published example: Hilkenmeier et al., [Systematic Reviews 15:191 (2026)](https://doi.org/10.1186/s13643-026-03228-4), Steps 2, 2b and 6 and author contributions. The calibration comprises 249+222=471 records, each independently assessed by three reviewers. Counting three rather than two gives 471×3+396+120=1,929 reviewer-record assignments rather than 1,458. Relative to the stated dual-review baseline of 5,028, the reduction is 61.63%, versus 71.00% using the published workload count. This assumes the additional 120 expert reviews are single assignments and that the same baseline and other stage counts apply. Additional time costs were not estimated.

The verifier also accepts `kind:"binaryAgreement"` with paired cell counts [TP,FP,FN,TN]. It separately calculates observed agreement, Cohen's kappa (separate rater marginals) and nominal Krippendorff alpha (pooled marginals and finite-sample correction). For two complete binary raters, with n records, p the pooled positive rating proportion and D the observed disagreement fraction, alpha = 1−D/[2p(1−p)×2n/(2n−1)]. It does not implement multi-rater or missing-rating alpha. Constant-category undefined coefficients are returned as null. In Hilkenmeier et al., Step 3's displayed alpha equation uses separate marginals and is algebraically Cohen's kappa. Confirm the actual implementation before claiming that the reported agreement scores or stopping decisions are wrong. See [Moss, Psychometrika](https://doi.org/10.1007/s11336-023-09945-2) for the finite-sample relationship of nominal alpha and pooled-marginal agreement. Both batch functions return CONTEXT_ONLY. Publisher HTML inspected; no original predictions or code run obtained. Nine additional development assertions passed (86 total).

### Paired-test feasibility from marginal counts (E01, E25)

The batch checker supports `kind:"pairedMcNemar"` with common paired sample size n and marginal success counts a and b. It enumerates the feasible overlap from max(0,a+b−n) to min(a,b), calculates discordant counts and the conventional exact two-sided conditional McNemar p-value for each possible pairing, and reports the full range. Marginal counts alone do not identify the actual pairing. This range is not a confidence interval; continuity-corrected, asymptotic, one-sided or otherwise modified tests require separate verification. Cohorts over 2,000 are held rather than incompletely searched. Very small probabilities may underflow in ordinary floating-point arithmetic.

Published example: Li, Sun and Tan, [Systematic Reviews 13:219 (2024)](https://doi.org/10.1186/s13643-024-02609-x), abstract, Statistical analysis and Results on the Meijboom 2021 database. The paper states two-sided testing and describes 32 reference-positive and 100 reference-negative records. For the positive stratum, GPT-4 and majority voting recover 26/32 and 32/32 respectively; if paired on those records, the exact two-sided p-value is 0.03125, rather than the reported 0.008 (uncorrected asymptotic p≈0.0143). For the negative stratum, 86 versus 63 correct classifications imply 23–51 discordances and a feasible exact p-value range of approximately 2.38e−7 to 0.00177, not p>0.50. The abstract's description of GPT-4 accuracy also needs reconciliation with the reported 84.0% Meijboom result. These are conditional reporting checks, not findings about the original prediction data. Publisher HTML prose inspected; full table view was inaccessible. Six new development assertions passed (92 total).

### Reference-stratified sampling and prevalence-dependent metrics (A08, E08, E28)

The batch checker accepts `kind:"referenceStratified"` with populationPositive, populationNegative and sampled cells in TP,FP,FN,TN order. It reweights true-positive and false-negative cells by the positive population/sample ratio, and false-positive and true-negative cells by the negative population/sample ratio. With representative sampling within each fixed reference stratum, sensitivity and specificity are unchanged, while ordinary accuracy, precision, NPV and F1 may change. This differs from prediction-stratified sampling, in which precision and NPV are invariant. Estimated cells are not observed corpus counts. The method does not calculate sampling uncertainty or correct nonrepresentative sampling. It returns CONTEXT_ONLY.

Published example: Ghossein et al., [JMIR Formative Research 2025;9:e58366](https://formative.jmir.org/2025/1/e58366), Methods and Table 1. The original cohort contains 21 reference-positive and 1,165 reference-negative citations; the sampled cohort includes all 21 positives and 100 randomly selected negatives. Reconstructing integer cells using nearest whole-percent rounding of sensitivity and specificity gives sample accuracies of 82.64%, 71.07%, 76.03%, 31.40% and 73.55% for ChatGPT 3.5, ChatGPT 4, Bard, Llama 2 and Claude 2 respectively, versus reported 83%, 72%, 77%, 34% and 73%. The first reconciles; the other four do not under conventional rounding. Truncation may explain the Claude 2 discrepancy but not the other three. Different denominators or scoring rules require clarification. For ChatGPT 4, reweighting its reconstructed cells gives conditional estimated corpus accuracy of 66.52%, not an observed corpus result. The publisher HTML and PMC HTML were inspected; no original predictions were obtained. Eight new development assertions passed, bringing the batch module to 100.

### Locked-threshold evaluation and malformed-input safeguards

The batch checker accepts `kind:"lockedThreshold"`, an explicitly fixed numeric threshold and a nonempty reviews array. Each review contains a unique id, binary numeric labels and finite numeric scores in equally sized, one-dimensional arrays. The comparator is inclusive (score >= threshold); all records at the boundary are retained. It reports per-review and pooled confusion matrices and performance metrics, retaining reviews with no reference positives and returning undefined ratios as null. The caller must independently establish validation/holdout separation, threshold provenance, record identity and reference-label quality. This function does not select a threshold or calculate uncertainty. It returns CONTEXT_ONLY; malformed inputs return HOLD_INVALID_INPUT through the batch interface.

Implementation-audit example: TITAN-SR, Pitre et al., doi:10.1016/j.jclinepi.2026.112514. In the released `src/analyses/lock_threshold.py` (blob 68fced24856107dfaca4ee128e46e52075916f95), holdout_counts checks array shape but, unlike positive_scores, does not check binary labels or finite scores. Re-executing the function logic on synthetic arrays at threshold 0.5 produces three reference positives and one recovered from labels [1,2] and scores [0.9,0.1]; with labels [1,0] and scores [NaN,0.1], it silently records one reference positive and zero recovered. Valid control [1,0] with [0.9,0.1] gives one positive and one recovered. These are robustness tests, not evidence of malformed records in the published benchmark. Source: https://github.com/InvestmentMDideas/TITAN-SR/blob/main/src/analyses/lock_threshold.py. The repository README explicitly discloses unavailable artefacts preventing exact manuscript reproduction. The published fixed-threshold recall should be distinguished from retrospective per-review ranking specificity. No independent model run or full-corpus adjudication was performed.

Ten additional development assertions passed in the Synthesis JavaScript execution environment (110 batch assertions total), covering fixed thresholds, ties, pooled versus per-review metrics, undefined class-specific metrics, nonbinary labels, nonfinite and null scores, mismatched and nested arrays, and duplicate review IDs. These are development checks, not independent validation.

### Full-reference prediction coverage and unresolved records (A03, B05, E08)

The batch verifier accepts `kind:"screeningCoverage"` with arrays of reference records (id, binary label) and prediction records (id, decision: include/exclude/abstain). It matches by stable ID, rejects duplicate or malformed records, and reports missing and abstained counts separately by reference class. It distinguishes sensitivity among definitive decisions from automatic positive recovery across the entire reference set. A separate retained-or-routed positive fraction assumes all unresolved records are forwarded to human reviewers; it is not a measured final recall. The tool also reports extra prediction IDs, total and positive-reference coverage, and auto-exclusion fractions using the complete reference denominator. Missing or abstained decisions are not automatically false-negative exclusions. The reference labels, identity mapping, and actual disposition of unresolved records require separate evidence.

Implementation example: Forbes et al., MechaScreener, doi:10.1017/rsm.2026.10124. The released src/analysis.py (blob c5b73e5a46f6d585616ca5eb2012b7a537deb4b7) loops over prediction entries and skips missing/unmatched IDs and records marked not screened. Reproducing the relevant Python loop with two eligible references and one ineligible reference, and predictions including one eligible and excluding the ineligible, gives conditional recall 1/1 = 100%, positive-reference coverage 1/2 = 50%, and automatic recovery 1/2 = 50%. The unresolved eligible record could still be recovered by human review. This is a synthetic implementation check, not evidence that the released benchmark actually omits any eligible record. Tables 2 and 3 have 25 additional unevaluated records beyond missing abstracts; Section 2.3 explicitly permits missing-title exclusions, which may explain the difference. Reconstructed correct automatic exclusions are 34,315/63,875 = 53.72% of all retrieved records if unevaluated records require manual review. The authors acknowledge missing inputs and scope their recall to the reconstructed evaluation libraries. The data files inspected through the connector were Git LFS pointers, so no actual record-level predictions or ground-truth labels were adjudicated. Ten additional batch development assertions passed in the JavaScript execution environment (120 total).

Sources: https://doi.org/10.1017/rsm.2026.10124 ; https://github.com/IEBH/mechascreener-paper/blob/main/src/analysis.py

### Matched workload denominators before and after deduplication (B11, B12, F04)

The batch checker accepts `kind:"dedupWorkload"` with retrieved, duplicates and screened integer counts. It reports raw-retrieval and deduplicated record-count savings separately, withholding the latter if the screened count exceeds the deduplicated population. Both are conditional scenarios, not time savings or observed software errors. Establish whether the manual and automated workflows actually screen the same records; do not automatically credit duplicate removal as a benefit of the AI screener.

Published example: Konzett et al., [Annals of the Rheumatic Diseases, 2026](https://doi.org/10.1016/j.ard.2026.05.006), Results and ASReview subsection. The safety review has 3,502 records after deduplication, but the ASReview workload calculation uses 3,837 and 766 screened. The original [safety systematic review](https://doi.org/10.1016/j.ard.2026.02.024) confirms 3,837 retrieved and 3,502 screened after deduplication. If the correct comparator is the deduplicated manual cohort, savings are 78.13% rather than 80.04%, a difference of 1.91 percentage points. Different actual screening populations may explain the denominator; author clarification was requested. The accessible published prose and original review support this observation; rendered PDF screenshot retrieval failed. Eight additional development assertions passed (128 total). No independently executed AI model or clinical conclusion is assessed here.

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

## v1.27 uncertainty diagnostic (E29)

Synthetic independent observations with signed residuals (1, −1, 1, −1) have MAE=1. Using NumPy's population SD convention, the signed-residual standard error is 0.5, whereas the standard error computed from the four absolute residuals is zero. The two illustrative normal intervals are 0.02–1.98 and 1–1, respectively. The latter is only an empirical plug-in illustration, not proof of zero population uncertainty. The usual sample-variance SE under independent sampling uses ddof=1; use trial-cluster-aware inference or an appropriate resampling design for correlated benchmark outcomes. Validate the actual evaluation version and dataset before interpreting published estimates. No independent validation of the checklist has been performed.

## v1.30 synthetic robustness examples

The public prevalence-extraction project `TongyuanBai/llm-meta-analysis-extraction` illustrates why lexical source checks and human-review status should be distinguished from numeric and semantic validation. Its `numbers.py` parser (blob 74894559ecd5a8dffc560ec4f8f7323ebeb356aa) returns positive 12 for a negative 12 and 12 for decimal-comma 12,5. Ordinary 12.5 and grouped 1,234 parse correctly. `text_verify.py` (blob 2b4aadbd66b18662c00c0604c2520495c818fc8a) uses page-level membership for table quotations; a synthetic swapped cell is accepted when all words and numbers occur somewhere on the page, motivating existing C05 and C11. Its analysis-table sort prioritises crude estimates before check status; an ERROR-labelled crude 80/100 can be exported with finite logit 1.386 while a PASS-labelled weighted estimate remains a different estimand and is not a valid substitute. A synthetic 102/100 fails the Freeman–Tukey transformation with a math-domain exception. The project explicitly retains review flags and requires human oversight; these are reproductions of selected source-code logic on synthetic inputs, not observations of errors in published clinical data, the full package or model performance. Source: https://github.com/TongyuanBai/llm-meta-analysis-extraction .

## Version history

- v1.33 (2026-12-15): adds B13 (117 specialised checks), distinguishing first-trigger stopping from separate-rule validation. The logical bound was checked with synthetic set arithmetic and published failure summaries; no tool rerun, software release or independent validation. Prior IDs retained.

- v1.32 (2026-12-14): adds E34 (116 specialised checks), separating Wilson score centre, observed proportion, confidence half-width and test standard error; motivated by independent reproduction of published boundary intervals and comparison statistics (doi:10.1371/journal.pdig.0001668). Prior IDs retained; no software release or independent validation.

- v1.31 (2026-12-14): adds E33 (115 checks), explicit full-cohort key reconciliation and empty/partial prediction tests. Motivated by synthetic tests of TrialPanorama's released screening evaluator ([code](https://github.com/Keiji-AI/TrialPanorama/blob/main/benchmark/tasks/study_screening.py#L189-L229)); no determination of historical published score impact, no software release or independent validation.

- v1.30 (2026-12-14): adds C13 and D18 (114 checks total) on numeric parser integrity and analysis-ready gating of flagged/invalid inputs. Motivated by synthetic tests of public prevalence-extraction code. Prior identifiers retained. No software release or independent validation.

- v1.29 (2026-12-14): adds E31–E32 (112 checks total), prompted by synthetic testing and inspection of the public evaluator for Tan et al. (doi:10.1007/s00799-026-00449-9). A missing final answer can be reconstructed by its scoring helper; the final-list function removes paper IDs and calculates corpus-level scores. Actual effects on the published benchmark are unverified. No software release or independent validation.

- v1.28 (2026-12-14): adds E30 and G13 (110 checks total), addressing shared ensemble outputs in rank tests and the distinction between blinded judging and model independence. Motivated by independent reconstruction of the published Table 2 Friedman comparison in Li et al. (doi:10.1017/rsm.2025.10066). No new independent validation or software release.

- v1.27 (2026-12-14): adds E29 (108 specialized checks total), distinguishing uncertainty for signed and absolute residual losses. Synthetic arithmetic verified using NumPy 2.3.5; no changes to software or its development-test count. Prior versions and identifiers retained.

- v1.26 (2026-12-13): operationalizes matched pre/post-deduplication workload denominator checks, with eight additional passing batch development assertions (128 total). All 107 specialised check IDs preserved; no independent prospective validation.

- v1.25 (2026-12-13): operationalizes full-reference ID matching and separates missing predictions, abstentions, automatic recovery and conditional recall. Ten new passing batch development assertions (120 total). All 107 specialised check IDs preserved; not independent prospective validation.

- v1.24 (2026-12-13): adds strict fixed-threshold evaluation and input-validation safeguards, inspired by a synthetic implementation audit of TITAN-SR. Ten additional passing batch development assertions (110 total). All 107 specialised check IDs preserved; no independent prospective validation.

- v1.23 (2026-12-13): operationalizes reference-stratified benchmark estimates and adds eight passing batch development assertions (100 total). All 107 specialised check IDs preserved; no independent prospective validation.

- v1.22 (2026-12-13): adds executable exact two-sided McNemar feasibility bounds from paired marginal counts, with six additional passing batch development assertions (92 total). No new checklist IDs or independent prospective validation.

- v1.21 (2026-12-13): operationalizes existing workload and metric-definition checks with reviewer-assignment accounting and separate two-rater kappa/nominal-alpha calculations; nine additional passing batch development assertions (86 total). No new checklist IDs or independent prospective validation.

- v1.20 (2026-12-13): operationalizes C04, E19 and E26 with conditional correct-value recovery bounds for substitution errors; eight additional passing batch development assertions (77 total). No new checklist IDs or independent prospective validation.

- v1.19 (2026-12-13): operationalizes E01, E03 and F04 with false-negative/false-positive error decomposition and time-saving scenario bounds; nine additional passing batch development assertions (69 total). No new checklist IDs or independent prospective validation.

- v1.18 (2026-12-13): operationalizes existing sampling-frame and weighted-performance safeguards A08 and E08 with prediction-stratified point estimates and eight additional passing batch development assertions (60 total). No new checklist IDs or independent prospective validation.

- v1.17 (2026-12-13): operationalizes A09 and E10 with exact-error-count confusion-matrix enumeration for unknown reference prevalence; seven additional passing batch development assertions (52 total). No additional checklist IDs or independent prospective validation.

- v1.16 (2026-12-13): adds E28 (107 specialised checks total), majority-class accuracy context and binary PABAK identity; seven additional passing batch development assertions (45 total). Prior checks preserved; no independent prospective validation.

- v1.15 (2026-12-13): operationalizes existing B08, B10 and E20 with strict sequential stage arithmetic and exact zero-miss uncertainty bounds. Adds nine passing batch development assertions (38 total). No additional checklist IDs or independent prospective validation.

- v1.14 (2026-12-13): adds E26–E27 (106 specialised checks total), one-to-one extraction metrics and necessary bounds for macro-averaged F1; nine additional passing batch development assertions (29 total). Retains all previous checks; not independent prospective validation.

- v1.13 (2026-12-13): adds E25 (104 specialised checks total), on printed metric equations, and a simple cell-sum formula verifier with six additional development assertions (20 total). Retains prior checks; not independent prospective validation.

- v1.12 (2026-12-13): adds E24, G12 and H10 (103 specialised checks total), covering complementary rates, reporting completeness versus factual accuracy, and source-provenance records. Adds seven batch-module development assertions (14 total). Preserves previous checks; no independent prospective validation.

- v1.11 (2026-12-13): adds E23 (100 specialised checks) on set-overlap denominators and introduces source-linked batch verification with seven passing development assertions. Preserves prior checks; no independent prospective validation.

- v1.10 (2026-12-13): adds E22 (99 specialised checks total), separating balanced and ordinary accuracy and testing linear metric identities across identically weighted averages. Adds nine passing JavaScript development assertions (21 total in screening module). Preserves all v1.9 checks; no independent prospective validation.

- v1.9 (2026-12-13): adds two checks (98 total) for seeded numerical stress testing and threshold-specific performance claims; adds 300-case synthetic REML regression comparison with conditional statsmodels interval checks. Prior versions retained; not independent prospective validation.

- v1.8 (2026-12-13): adds three checks (96 total) on REML convergence, explicit Hartung–Knapp/prediction-interval conventions and stage-specific reference cohorts. Introduces a limited Python REML and interval reference with four synthetic profile/score fixtures and conditional statsmodels checks. Prior versions retained; no independent prospective validation.

- v1.7 (2026-12-13): adds three checks (93 total) on numeric versus fuzzy-string agreement, Mantel–Haenszel common odds ratios and outcome identity in recall metrics. Adds a Mantel–Haenszel OR function with four statsmodels reference fixtures and ten additional passing development assertions. Retains prior versions; not independent validation.

- v1.6 (2026-12-13): adds four checks (90 total) on PRISMA count reconciliation, binary effect inputs, pooling specifications and reciprocal confidence intervals; introduces a separate binary-effect arithmetic checker (16 development self-tests). All v1.5 checks preserved; no independent validation or change to core Synthesis software.

- v1.5 (2026-12-13): adds three checks (86 total) for WSS definitions, screened-count and rank feasibility, and optimal-configuration claims. Extends the optional checker with five additional development self-tests (12 total). All v1.4 checks preserved. No independent validation or change to core Synthesis software.

- v1.4 (2026-12-13): adds three checks (83 total), on workload/prevalence consistency, language-cohort comparability and citation estimands; introduces the optional experimental screening benchmark checker with seven development self-tests. Preserves all v1.3 checks. No independent validation or change to core Synthesis software.

- v1.3 (2026-12-13): adds six checks (80 total) on sequential recall ceilings, pre-screen filtering losses, paired model comparisons, uncertain-label mappings, precision/recall interpretation and asymmetric adjudication; adds a sequential screening ledger. Preserves all v1.2 checks. No independent validation or software change.

- v1.2 (2026-12-13): adds ten checks (74 total), including integer feasibility of reported metrics, cross-stage result identity, deterministic output preservation, semantic source support, and distinctions between stage-controlled and end-to-end evaluation. All v1.1 checks preserved. Informed by review of Manalyzer (arXiv:2505.20310v2) and MetaRigor (arXiv:2611.27713v1); neither tool independently executed. No software change or independent validation.

- v1.1 (2026-12-13): adds 13 specialised checks, six operational gates, explicit metric/coverage formulas, sample-size illustration, and a five-run reproduction matrix. Preserves all v1.0 identifiers and rules; no independent validation or software change.

- v1.0 (2026-12-13): initial AI evidence-synthesis study-type module, 51 detailed checks in eight domains. Retains v1.3 general checklist and evidence/disposition vocabulary; no change to the core methodology or software version.
