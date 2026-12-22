# Synthesis — human review checklist (v1.3 companion)

**Start here if you are an author, reviewer or editor.** Use this current experimental checklist with a manuscript and its source documents. No code or AI is required. **Updated 22 December 2026 (experimental feedback-informed checks).** A completed checklist does not certify a paper or establish detection accuracy. The [start page](SYNTHESIS-START.md) explains the manual, optional AI and local capture routes.

**Before starting:** Confirm that you are permitted to access and process each source. Respect publisher terms, requests not to contact authors and any research-ethics requirements. Do not upload restricted manuscripts or personal data into external AI systems without permission.

**Study-type extension (14 December 2026):** For AI-assisted systematic reviews, meta-analysis tools, validation studies, benchmark datasets and performance claims, apply the [AI evidence-synthesis validation checklist v1.32](SYNTHESIS-AI-EVIDENCE-SYNTHESIS-CHECKLIST-v1.32.md) alongside this general checklist. The extension adds 116 checks across eight domains; it is experimental and has not been independently prospectively validated.

## Start with six core checks

For each claim record **Pass / Review needed / Insufficient evidence / N/A** and a source locator. **Pass** applies only to the stated check and material reviewed. **Review needed** is not confirmation of an error. Give a reason for **N/A**. Missing or inaccessible evidence is **Insufficient evidence**, never N/A or Pass.

| Core | What to do | Result and evidence |
|---|---|---|
| 1. Find the claim | Check its exact wording and location in the correct version, including corrections. Inspect uncertain extracted symbols and table alignment. | |
| 2. Match the source | Find the supporting passage or data. Match the population, comparison, outcome, timepoint, units and analysis/data-cutoff version. | |
| 3. Establish the denominator | Identify who or what was counted, exclusions, missingness and analysis population. Use the [participant worksheet](SYNTHESIS-PARTICIPANT-WORKSHEET.md) for count comparisons. | |
| 4. Check the calculation | Establish the model, effect measure and precision first. Check repeated same-result values and explicit scale limits; leave ambiguous rounding ties unresolved. Save inputs, formula and actual working. If code runs, save its versions, command and raw output. | |
| 5. Try to explain the mismatch | Test rounding, different populations, methods, coding, versions and footnotes against the source. Leave an untestable explanation unresolved. | |
| 6. Record and recheck | Keep matching claims and abstentions as well as concerns. Separate labels, numbers, analyses and impact. After a revision, complete the sweep below. | |

Record the sections and claims reviewed, missing materials and remaining checks. For long papers use fixed section batches and stable claim IDs. Do not describe a partial review as complete.

**Next:** Use the relevant detailed checks below, the [worked public examples](SYNTHESIS-WORKED-EXAMPLES.md), or the [optional AI prompt](SYNTHESIS-COPY-PASTE-AI-PROMPT.md). The [methods guide](SYNTHESIS-METHODS.md) explains the evidence labels and software limits.

## Sweep after revisions and before submission

Repeat after changes to data, populations, models, units, labels, tables, numbering or wording, including editorial and proof changes.

1. Log what changed and why, with the previous and revised document/file versions.
2. Locate every affected occurrence in the abstract, text, tables, figures, legends, supplements, source-data sheets and code. Record inaccessible and unchecked locations.
3. Recheck the meaning as well as the number. Look for copied adjacent columns, reversed groups, stale SD/SE headings, units, reference numbers and table/figure links. One heading may not describe every data block.
4. Recalculate affected results from the authorised source. Distinguish a presentation edit from a change to inputs, analysis or interpretation. Do not infer unchanged conclusions without checking the affected claims.
5. Check a nearby unaffected result to detect unintended changes. Review the rendered final files where available.
6. Record each location as checked, intentionally different with a reason, or unresolved. A blocked location keeps that part of the sweep incomplete.

Copy one row per affected occurrence. Keep this log private when it concerns a manuscript.

| Change ID / claim ID | Old and new file/version | Location | Required update or reason for difference | Recheck and saved working | Checked / unresolved | Reviewer/date |
|---|---|---|---|---|---|---|
| | | | | | | |

## Detailed checks when relevant

Use the same four results as the core. Apply the relevant study-type checks even when simple arithmetic agrees.

| Item | Human-readable question | Result | Evidence or notes |
|---|---|---|---|
| 1 | Is this the correct current version of the paper, including corrections? | | |
| 2 | Are the abstract's numbers and conclusions consistent with the full text? | | |
| 3 | Do tables, figures, text and supplementary files agree on results and recommendations, including eligibility, age boundaries and logical qualifiers such as “not”, “and” and “or”? | | |
| 4 | Do reported counts and percentages agree with the stated denominators? | | |
| 5 | Are confidence intervals ordered correctly, on the intended scale and consistent at repeated same-result locations? Containment alone cannot verify their endpoints. | | |
| 6 | Are units, labels, figure axes and treatment directions consistent? | | |
| 7 | Do references actually support the specific claims attributed to them? | | |
| 8 | Do the population, intervention, comparator and endpoint, including its primary or secondary status, match the cited source? | | |
| 9 | Are follow-up windows, analysis populations, data cutoffs and endpoint definitions consistent, including permanent discontinuation versus temporary interruption? | | |
| 10 | Does the reported analysis match the protocol, registration and statistical analysis plan, or are changes explained? | | |
| 11 | Are effect measure, estimand, adjustment and model identified before comparing estimates? | | |
| 12 | Are missing data, censoring, multiplicity and variance methods explained and appropriate to the claim? | | |
| 13 | If checking a P value, have the test identity, null, sidedness, scale and input precision been established? | | |
| 14 | Have rounding and legitimate statistical-method differences been checked against the source? | | |
| 15 | For a review/meta-analysis, are included studies, outcomes and extracted values traceable to their sources? | | |
| 16 | Have duplicate trial families, overlapping participants and shared controls been identified and handled? | | |
| 17 | For network meta-analysis, are treatment nodes, transitivity and consistency assumptions examined? | | |
| 18 | For IPD or reconstructed survival analyses, are data provenance, censoring and reconstruction limitations documented? | | |
| 19 | If code/data are available, do their definitions and outputs correspond to the reported analysis? | | |
| 20 | Have I actively sought the strongest benign explanation and recorded what would refute my concern? | | |
| 21 | Is the evidence sufficient for this specific assessment? Record Insufficient evidence when it is not. | | |
| 22 | Have I recorded both flagged and unflagged items, rather than reporting only apparent problems? | | |
| 23 | Have I verified that each quoted phrase actually occurs in this exact paper and section, including the rendered table or figure where extraction is uncertain? | | |
| 24 | Before linking a coefficient to an HR/OR, have I checked predictor coding, reference category, contrast size and units? | | |
| 25 | Have I distinguished observed counts, respondent-specific denominators, exposure-adjusted rates, weighted estimates and marginal standardisation? | | |
| 26 | For a numerical claim, are the inputs, formula and actual working saved; if code was run, are its script, versions and raw output saved? | | |
| 27 | If there is a reply, have I compared it with the original question and rechecked its explanation and counterevidence for each separate point? | | |

## Additional meta-analysis verification checks (13 December 2026)

Apply these supplemental, experimental checks to quantitative syntheses alongside the six core and 27 detailed checks. They are not an independently validated detection instrument. Record the precise source, analysis and disposition for each applicable item.

| ID | Check | Evidence to preserve |
|---|---|---|
| MA01 | Verify first online publication, version, corrections, retractions and expressions of concern for the review and its included studies. | Publisher/registry notices and dates; distinguish acceptance, indexing and issue dates. |
| MA02 | Map each report to its trial or cohort family; check registrations, recruitment periods, centres and numerical fingerprints for possible overlap. | Trial IDs and adjudicated overlap; matching numbers alone are not proof of duplication. |
| MA03 | Reconcile total enrolment, eligible arms, randomized, safety, full-analysis, per-protocol and outcome-specific denominators. | Participant flow and exact analysis populations. |
| MA04 | Verify intervention dose, schedule, comparator, outcome definition and assessment time against eligibility and source. | Source-defined arm/outcome/timepoint; document protocol amendments and justified differences. |
| MA05 | Distinguish confirmed zero events from missing, unreported, inaccessible or differently defined outcomes. | Source evidence for zero; never impute zero from silence. |
| MA06 | Harmonize safety and efficacy endpoints before pooling (e.g., all adverse events, treatment-emergent, treatment-related and serious events). | Endpoint definitions, ascertainment windows and denominators. |
| MA07 | Check individual effect estimates, pooled estimates, Q/df/I², interval methods and weights against exact inputs; account for shared controls, clustered designs and dependent outcomes. | Model, estimator, covariance/adjustment, source data and reproducible working; abstain if inputs are unavailable. |
| MA08 | Test justified alternative doses, analysis populations, missing-data scenarios and corrected extractions. For each outcome and arm, reconcile observed versus randomized counts, quantify missingness, and where informative calculate extreme bounds and clinically plausible tipping-point scenarios with explicit assumptions. Link missingness to the result-specific risk-of-bias assessment. | Original reconstruction and clearly labelled counterfactuals; show missing counts, assumed event risks and sensitivity of direction/interval; extreme scenarios are not predictions and sensitivity is not proof of error. |
| MA09 | Verify simulation assumptions against cited sources and observed subgroup data; distinguish indirect predictions from randomized comparisons. | Assumptions, priors, baseline risk, uncertainty, estimand and sensitivity analysis. |
| MA10 | Check equivalence/noninferiority margins and predictive claims; nonsignificance or an interval crossing the null does not establish equivalence. | Prespecified margin, test and appropriate interval. |
| MA11 | Recalculate absolute effects and NNT/NNH with explicit comparator and time horizon; if the RD interval crosses zero, do not present a single bounded benefit interval or treat the point estimate as established benefit. | RD, interval, reciprocal calculation, simulation/observed distinction and decision rule. |
| MA12 | Compare narrative descriptions of included studies against their actual results, including clinically important adverse or inconclusive outcomes. | Primary-source passage and full context; distinguish selective summary from demonstrated misstatement. |
| MA13 | Reconcile each eligible study against each outcome-specific synthesis, including studies used for other outcomes but omitted from the primary analysis. | Study-by-outcome matrix; eligibility, availability, analysis population and reason for every omission; assess effect of plausible inclusion separately. |
| MA14 | For indirect and simulated head-to-head comparisons, separate within-study randomized relative effects from between-study differences in absolute control risk. Check whether a common comparator is sufficiently comparable, effect modifiers are balanced, and target-population baseline risks and uncertainty are justified. | Control risks by comparison, anchored indirect estimate if defensible, transitivity assessment and sensitivity to alternative baseline risks; do not infer comparative superiority from crude arm rates. |
| MA15 | Check that the named risk-of-bias tool and version match the actual domains, judgement categories, unit of assessment, signalling questions and design-specific variant. For RoB 2, assess a specific result using the appropriate trial-design version; distinguish older RoB 1 categories from RoB 2, and do not infer high risk solely from lack of blinding. | Tool version, domain-level supporting passages and outcome-specific judgements; reconcile protocol, methods, graphics and sensitivity exclusions. See [Cochrane Handbook chapter 8](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08). |
| MA16 | For a composite or diagnostically defined endpoint, reconcile the exact components, testing method, thresholds, specimens and timepoints; distinguish active from historical disease, and overlapping component counts from unique composite events. Check prespecified outcome-selection hierarchy and do not combine correlated alternative measurements as independent studies. Crosswalk each study/outcome against a prior synthesis when available, verifying any discrepancy in availability or timepoint against the primary report; differences in eligibility or access can be legitimate. | Source-defined case definition, assay and specimen, component and composite denominators, joint counts if needed, and sensitivity to alternative definitions; when overlap is unknown, do not derive composite events by addition. Record the prior review's outcome definition and extraction limitations separately. |
| MA17 | Reconcile component-specific exposure with the total session or regimen duration in multi-component interventions; compare like with like before flagging an extraction. | Raw source wording, arm, component, minutes/dose per component, total, frequency and whether the variable enters the model; a missing label can be a clarification without an erroneous value. |
| MA18 | For a claim of noninferiority or equivalence, identify the direction of benefit, prespecified margin and analysis population, and test the interval against that margin. Identify whether a P value is for the effect, heterogeneity, interaction or a different test; a heterogeneity P value cannot establish comparative efficacy. | Margin provenance, analysis method and confidence level, effect and interval, exact P-value label; hold if margin or test is unavailable. |
| MA19 | Reconcile study-selection numbers by unit and stage: database records, reports sought/retrieved, excluded reports, included reports and unique studies. Check disjoint/exhaustive exclusion categories, additional search branches and duplicate counting before subtraction. | Source flow diagram and narrative, stage-level arithmetic, definitions and legitimate reconciliation; a text-only discrepancy is not evidence that eligible trials were missed. |
| MA20 | Identify whether repeated AI-generated estimates are faithfully reported raw model outputs, transcription errors, or errors in a subsequent evaluation metric. Do not treat repetition alone as a paper error. | Versioned original model output, task/endpoint identifiers, comparator extraction, code, metric denominator and working; independently verify author explanations where possible. |
| MA21 | For each pooled row explicitly label measurement setting, analysis population and outcome definition; distinguish randomized-population outcomes from conditional outcomes after post-randomization events. Where arms, measures or timepoints are correlated, verify the actual variance/dependence handling before comparing pooled effects. | Source-linked trial/arm and outcome ledger, primary estimand, condition and denominators, duplicate/dependence map, alternative analysis and limitations. |

For each reconstruction, retain results that agree, unresolved mismatches and checks that could not be completed. Verify the rendered forest plot and supplementary tables when available before asserting a published analysis is incorrect. Consolidate independently verified questions and respect contact permissions; an observation is not an author-confirmed error.

## Reproducibility and correspondence gate (22 December 2026)

Before approved outreach, preserve a compact evidence packet: exact article version and locators, legally shareable source evidence or explicitly labelled transcription, exact extracted inputs and arithmetic, assumptions, any runnable analysis with software/version and raw output, and explicit NOT_RUN when no model was fitted. Use the smallest issue-specific demonstration; do not imply that a possible check is implemented or validated. Keep correspondence and unshareable evidence private, and state that independent work is not undertaken on behalf of an employer.

Check the official journal contact route, DOI, author identity, previous sends/replies, exclusions and no-contact requests. Track successful submission, actual delivery/bounce, author response and editorial response separately. A sent message is not delivery; repair a bounced journal copy without repeating the author contact. Do not resend solely to demonstrate a new workflow. Requests for code/data must not be represented as fulfilled until the actual materials have been verified and delivered.

**Correspondence sequencing.** Record the journal's verified preferred post-publication route and timing before sending. For ordinary source-backed reporting queries, use author-first communication when requested by the publisher or when no suitable direct journal contact is listed; do not default to copying a research-integrity mailbox. A two-week author-response window is a reasonable provisional default where applicable, not a universal publisher policy; record any journal-specific interval. If a reply arrives, independently recheck the original points before deciding whether the concern remains. After the applicable window without reply, or after a source-rechecked unresolved response, consider a verified editorial route through manual review, not automatic escalation. For immediately material safety concerns, request human review of an appropriate verified route; the ordinary waiting period does not preclude that review. A bounced author copy is not confirmed receipt: do not bypass a rejection or repeat the author contact automatically. If the journal already received or was copied on the enquiry, keep that routing attempt separate and do not duplicate it. Respect opt-outs and prior contacts. The advisory helper `scripts/synthesis_correspondence_gate.py` makes these states explicit; it cannot send messages and its synthetic tests do not establish real-world delivery or validate scientific findings.

## Review record (copy once for each possible discrepancy)

- **Paper and version / DOI:**
- **Source permission and access route:**
- **Exact claim location and wording:**
- **Original enquiry:** clarification request / error allegation (record each point separately)
- **Comparison source, version, analysis/data cutoff and location:**
- **Source-defined scale limits and applicability, if relevant:**
- **What seems inconsistent (without assuming an error):**
- **Issue class, separately for each point:** label/presentation / numerical value / analysis or code / citation / methodological discussion
- **Impact:** display only / numerical result / interpretation or conclusion / undetermined (record supporting evidence, not an assumption)
- **Recalculation or methodological check, with assumptions:**
- **Saved inputs and working / script and raw output (if executed):**
- **Are the estimates genuinely comparable?** Yes / No / Unclear
- **Strongest benign explanation and how checked:**
- **Registered original points, answered/unanswered status and attachments inspected:**
- **Reply, source recheck and counterevidence (if any):**
- **Point outcome:** concern persists / resolved enquiry / false-positive allegation / version-limited / methodological discussion / unresolved
- **Source-support:** SUPPORTED / CONTRADICTED / OVERGENERALIZED / UNSUPPORTED_CITATION / SOURCE_UNAVAILABLE / NOT_ENOUGH_INFO
- **Evidence maturity:** SCREENED / SOURCE_BACKED / REPRODUCED / INDEPENDENTLY_ADJUDICATED
- **Disposition:** FLAG / RECONCILED / DISCUSSION / HOLD / NO_FLAG
- **Severity (if justified):** S1 / S2 / S3 / S4 / S5 (not a confidence score)
- **Reviewer and date:**
- **Correspondence stage, if relevant:** not sent / acknowledged / author-confirmed point / disputed / correction requested / verified published correction / resolved enquiry / unresolved
- **Follow-up:** None / independent review / seek clarification subject to contact permissions

**Decision rule:** A mismatch is not automatically an error. If sources, versions, endpoint identity, estimator or precision are insufficient, record **HOLD / NOT_ENOUGH_INFO** or **NOT_COMPARABLE** rather than alleging a mistake. An email acknowledgement is not author confirmation; author confirmation is not a published correction. Preserve a record of negative and abstained checks. Do not contact authors automatically.

**Handling a reply:** Disagreement alone does not prove the enquiry wrong, and acknowledgement of one typo does not validate all its other points. A resolved clarification question is not automatically a false-positive error allegation. Register all original questions: a reply to one does not answer another. Read any relevant response attachment before summarising it, and record unavailable attachments as unresolved. Editorial closure or an unavailable correction route does not settle scientific correctness. See the [response-review procedure](SYNTHESIS-RESPONSE-REVIEW.md) for the evidence needed to close, retain or withdraw a concern.

**Technical detail and limits:** [Methods guide](SYNTHESIS-METHODS.md) · [Synthesis overview](SYNTHESIS-v1.3-CANDIDATE.md) · [Blinded validation plan](SYNTHESIS-v1.3-BLINDED-VALIDATION-PLAN.md) · [Audit packet](SYNTHESIS-v1.3-AUDIT-PACKET.md). The v1.3 candidate remains experimental and has not undergone independent prospective real-paper accuracy validation.
