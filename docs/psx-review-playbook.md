# PSX review playbook

**Version 1.2 · 25 December 2026 (additional arm-identity, source-quotation, effect-field and PDF-navigation amendment; prior versions remain in Git history)**

Paper-based Search, Screening and Extraction (PSX) makes each eligibility decision and data point traceable to the original evidence. These are workflow requirements for new reviews, not a claim that an existing review has cleared them.

Start a new review with the [review release checklist](psx-review-release-checklist.md). This file is the canonical source for the GitHub Pages playbook; update both from the same revision.

## 1. Lock the protocol before screening

- Timestamp a versioned protocol and record the question, eligibility, eligible designs, comparators, outcomes and time windows, estimands, risk-of-bias plan and statistical decision rules. Separate the original protocol from dated amendments, with reasons and whether outcomes had already been inspected. Label retrospective work honestly.
- Treat three trials as a topic-selection preference, never an inclusion cap. Log every prespecified outcome, including unreported, unavailable and not poolable; document why. Separate exploratory additions and changes from planned analyses.

## 2. Finish and sign off the searches first

- Start with PubMed and ClinicalTrials.gov. Build a precise priority lane and a more sensitive backstop using intervention and trial aliases, synonyms and registry identifiers. Justify database coverage by question; add sources if coverage is inadequate. Save exact runnable strategy by platform, dates and time zone, filters, exports and identifiers, deduplication logic and counts.
- Use prior meta-analyses to seed known studies and trace report families, not to define the universe. Check references, forward citations and the gap since earlier searches. Check broad-only and registry-only records. Never discard the tail or remove previously retrieved identifiers merely to reduce workload. Record known-item recovery, investigate misses and obtain independent search-method review before freezing the inventory for formal screening.
- Keep retrieval counts, unique records, report families, studies, AI proposals, human decisions and adjudications separate. A priority queue orders work; it is neither a screening result nor a cutoff. Link a readable search register, exact queries and machine-readable exports from each review page.

## 3. Run genuinely independent human screening

- AI may prioritize records, locate eligibility evidence and suggest decisions, but must not silently exclude items or count as a human reviewer. Reviewers can go straight to a labelled full text or registry entry when it resolves eligibility; do not force an abstract reread just to check a box.
- Have two reviewers make independent protocol-based eligibility decisions and record reconciliation or third-person adjudication. Keep independent decisions hidden from each other until locked; provide a source-first route that can mask AI suggestions. Track records awaiting retrieval, exclusions and reasons, and PRISMA flow. Link multiple reports to each study without conflating cohorts or counting pooled papers as new trials.

## 4. Make every extracted value quick to verify

- Show the prefilled candidate beside its original evidence as soon as the page opens. Use genuine, marked source pages when sharing is permitted; otherwise use actual, permitted source crops or small factual number thumbnails with a precise source link. Make real thumbnails visually recognizable and explicitly label them as source screenshots. If an image cannot be shared, mark it unavailable, link the original and route to authorized verification. Do not present a typed repeat as evidence or a transcription as a screenshot.
- ClinicalTrials.gov data can be rendered directly from the official structured record in a screenshot-style panel, explicitly labelled as registry data, not a screenshot. Show the record/version, outcome, group, time, units and exact record location. For PDFs, mark the relevant row and column with a page/table locator.
- Give each value and source marker the same ID. Connect them with visible, differently coloured and patterned lines that do not merge; retain labels and source links on small screens. Forest-plot points open that evidence on hover, focus and tap. Show inputs and calculation separately when a result is derived.
- Two humans independently verify all extracted outcome fields against primary sources and reconcile differences. One verifier plus AI is not two independent human reviewers. Include arm, outcome definition, estimand, time window, unit, denominator, analysis population, effect and interval. Distinguish unavailable data from zeros. Reviewer controls must actually work: Confirm requires source inspection, Correct requires a corrected value and locator, Unsure requires a reason, and Clear removes stale input. Export reviewer decisions privately with provenance; propose no public reviewer data.

- Use the original publication's treatment names consistently in question wording, figure labels, answer choices and exports. If a review uses a normalized contrast, show the mapping once, explicitly; never switch directions or use an unclear arm A/B alone.
- For every marked source, display enough surrounding context to verify the result: the row/column labels and complete header including group sizes, endpoint unit and time, and the pertinent table or figure footnotes. Show an additional complete, marked image where a footnote sits on a different page. Exact field arrows can supplement, but not replace, this context. Check that endpoints of connectors actually reach the relevant source glyph at desktop and phone widths.
- Also provide selectable, copyable source text comprising complete relevant sentences or table cells with headers and footnotes, not fragments that stop before a numerical result. Verbatim text and factual transcription/summary are labeled separately; if unavailable, state why and link the exact authorized source. Check copied output itself and retain an accessible fallback if clipboard permissions fail.
- Separate each arm's randomized N, outcome-evaluable N, observed events, reported denominator, missing outcomes, and sensitivity/imputation result where relevant. Record whether denominators are explicitly reported or calculated, their basis, changes from randomization to analysis, crossovers and assignment versus receipt; never silently replace a reported denominator with a derived one. Keep conflicting Methods, table, figure and Results claims as separate source facts, not one inferred correction.
- Give every question an optional discrepancy/notes box even on Confirm, and include it in the private export with stable question ID. Notes alone do not mean a reviewer confirmed a value. Persistent drafts, corrected values and previous verified decisions must remain separate; preserve frozen reviewer-pack IDs and original exports, issue a new version for revised questions, and never backfill responses.
- Screen reader figure names use plain human-readable text with arm, measure, source location and key values; no raw HTML/Markdown/URL markup in alt or ARIA labels. Test actual visible evidence and copied text, keyboard/touch and note save/export/clear on desktop and mobile; turn unresolved source context or accessibility into an explicit hold rather than assuming all packs pass.

- Treat risk-table rows, curve legends, and tabular arm headings as independent label evidence. When plots omit risk-row labels or arm order differs among figures/tables, explicitly flag the discrepancy. Cross-check each row against the time-zero number at risk and the reported analysis population and group size, alongside the original legend, color/line style and table heading. Time-zero N is not necessarily randomized N; where counts are equal, absent or otherwise non-identifying, do not infer row identity from order, curve proximity, expected treatment effect or a previous figure. Retain the ambiguity and obtain independent confirmation or authoritative clarification; keep reconstruction, arm-specific extraction and pooling that require the unresolved mapping on hold.
- For wording discrepancies, retain each source statement separately with its exact page/section/table/footnote locator. Use a short, exact quotation of the relevant conflicting wording when source rights permit; otherwise give a clearly labeled factual summary and precise source link. Do not reconstruct inaccessible or restricted text or present a paraphrase as a quotation.
- When a reported hazard ratio enters a synthesis, create distinct source-check fields for the reported HR and the lower and upper confidence limits (including their stated confidence level, direction, comparator, outcome, follow-up, model and analysis population). Give each its own exact source marker and verification status; never silently substitute an estimated/reconstructed HR, a P value, a visually read risk, or an unreported confidence limit. Calculated log HR/SE and reconstructed quantities must be identified and independently checked as derived inputs.
- Always display a verified one-based PDF page number next to the marked evidence and source link, plus printed journal page number if available. Verify both against the actual source version. A URL fragment such as #page=8 may open a download rather than advance to the page; also offer explicit fallback instructions: if the PDF downloads, open it and navigate to the displayed PDF page in the page-number control, then check the printed page/table/figure/footnote locator. Do not invent a page number if the source is unavailable.

Reviewer usability feedback on the updated evidence-first pack described clearer labels, complete source context, question-specific notes and accessibility as useful improvements. Continue testing those features with each new pack and record unresolved feedback; do not publish reviewer identities, correspondence or raw responses, or treat usability approval as scientific verification.

## 5. Preserve evidence for reuse without inheriting conclusions

- Use SourceArtifact → EvidenceField → VerificationEvent → ReviewUse. Record canonical identifiers, rights, retrieval timestamp and source digest; stable trial, arm, endpoint and locator; literal and normalized values; a field fingerprint and signed reviewer event. Keep old versions traceable when sources or fields change.
- Carry forward a verification only if the exact source version and field fingerprint match, authenticated human provenance exists and the new protocol accepts the field. Eligibility, risk of bias, pooling and editorial approval stay review-specific. Keep the evidence-reuse view optional; never replace the source panel with it.

## 6. Analyse the right question and show your workings

- Use fit-for-purpose methods, not complexity for its own sake. Respect randomization units, correlated multi-arm contrasts, comparators, time points and populations. Keep people distinct from recurrent events, survival effects from reconstructed risks, and overlapping trial reports from independent evidence. No pooled result if the estimands are not comparable.
- Pre-specify risk-of-bias and certainty approaches, pooling and small-study safeguards. Use defensible sensitivity analyses for small numbers of trials, missing data or alternate assumptions; label exploratory models and their limitations. Check calculations independently, pin data and code, and put readable charts and results ahead of downloads. Include source-linked forest plots and accessible labels.

## 7. Give every review its own page and release gates

- Each review gets a separate GitHub Pages entry point with visible Protocol, Search, Screening, Evidence, Charts and Paper sections. Write Methods, Results and Limitations from the auditable record. For Introduction and Discussion, provide author prompts, references and source evidence; do not invent findings, citations or human approvals.
- Show what is AI-prefilled, human-verified, reconciled, independently reproduced and editorially reviewed. Run separate clinical, statistical, source/provenance, editorial and accessibility checks. Verify public links and the latest deployment; test reviewer controls, evidence on load, keyboard/touch paths and exports before marking a release complete. Keep restricted material, correspondence, reviewer identities and raw review receipts off public pages.
- Disclose permitted AI use, including tool/model/version, tasks, oversight and checks. No Claude in this workflow. Use RAISE as a reporting and validation reference, not as certification. Treat PRISMA reporting and rigorous editorial review as publication gates; PMC evaluates journals separately. A working draft is not a published PMC submission article.
- Target less than one hour of human screening and extraction per review where feasible. Measure actual person-time, including retrieval, reconciliation and adjudication, and audit missed inclusions and field errors. Never skip evidence or claim a sub-hour result because the interface looks fast.

## References

- [RAISE joint position statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC12577299/)
- [Cochrane Handbook: collecting data](https://training.cochrane.org/handbook/current/chapter-05)
- [PRISMA 2020](https://www.prisma-statement.org/prisma-2020-statement)
- [PRISMA-S](https://www.prisma-statement.org/prisma-search)
