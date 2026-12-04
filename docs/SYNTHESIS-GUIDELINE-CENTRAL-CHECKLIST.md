# Synthesis: Guideline Central pocket-guide checklist (v0.2)

**Purpose:** Verify that a pocket guide preserves the meaning and grading of its governing guideline. This is a human review checklist, not clinical advice, an official Guideline Central document, an endorsement or a validated accuracy claim. Use the [general Synthesis checklist](SYNTHESIS-HUMAN-CHECKLIST.md) for deeper numerical or study-level checks.

## 1. Define the review

- Where a pocket guide and linked clinician summary both exist, review the pocket guide only; review the clinician summary if no pocket guide exists. Keep patient summaries for a separate review. Record the reviewed URL, publication/version and date checked; note the sections in scope.
- Identify the controlling guideline, edition and authoritative source(s), including relevant supplements, focused updates and corrections. Log all verified co-publication DOIs/PMIDs for the same guideline. Check each correction trail; match the changed passage, not just the correction title, before merging duplicates. Distinguish a publisher correction from a later clinical update.
- Treat web, eGuide and print as separate editions. Record exactly which edition was inspected and which has a confirmed issue. A fix in one is not evidence of a fix in another. Consolidate the same correction across editions once, listing each affected location.
- Access only authorised material. Login is not permission to bulk collect, upload restricted material to AI, or publish it. Keep licensed extracts, screenshots, unpublished guides and correspondence in approved private records.

## 2. Compare the current rendered guide with its source

| Check | What to verify |
|---|---|
| Recommendation | Compare the exact action, direction and strength. Check do/do not, recommended/reasonable/may consider, screening versus treatment, exclusions, exceptions, decision conditions and sequence. A shorter paraphrase or a move between table and prose is fine if clinical meaning is preserved. |
| Population and thresholds | Match the eligible population and any risk group, age, cutoff, inequality, units, timescale, comparator or follow-up. Resolve inclusive/exclusive boundaries, combined conditions, and qualifiers such as “and,” “or,” and “unless.” |
| Strength / certainty | Record the source’s exact classification and grading framework (for example, class of recommendation and level of evidence, as separate fields). Check that each attaches to the correct recommendation, subgroup and version. Do not infer a grade, map across frameworks or derive it from a supporting study unless the source itself prescribes an explicit mapping. If ungraded, distinguish “not graded in the source” from “grade not verified.” If a grade was expressly instructed by the issuing society, do not change it without confirmation from that issuer. Log the discrepancy as an editorial query until then. |
| Tables and algorithms | Inspect rendered tables, footnotes, legends and arrows. Check dropped or shifted conditionals, row-to-grade alignment, dose units, route, frequency, duration, absolute limits and branches. Compare the same rule across the take-home text, recommendation, table and figure; check the figure destination against the actual local caption and patient group. For a compound threshold, verify each label-value pair and the Boolean connector, not just the numbers. Escalate medication- or direction-changing errors for editor review; do not propose a numerical change without exact source support. |
| Evidence and corrections | Trace citations only as far as needed to resolve a material claim. Verify the cited endpoint, comparison, population and follow-up before challenging a guideline summary. A new study or different result does not override the governing recommendation. When checking an erratum, compare the actual corrected passage with the currently displayed guide as well as the earlier version if available. |

Seek benign explanations: an intentionally abridged guide, preserved qualifier elsewhere, a different applicable population or framework, an authorised local adaptation, a superseded edition, or table rendering/OCR artefact. Record why they do or do not explain the discrepancy. Do not flag MeSH/indexing metadata, endorsements, citation style, minor legitimate date variations, or differences in presentation that preserve content. Link, typography and layout issues are out of scope unless clinically material or necessary to verify a substantive claim. Log a whole-document fix once in the overview; do not repeat it by section. For any single discrepancy repeated in multiple places, record affected locations together.

## 3. Log, triage and sign off

Keep one review-log row per guide/edition when the tracker is organised that way. Number distinct issues within that row and keep separate dispositions for each; otherwise use one row per distinct issue. Review existing rows before adding an issue. A grouped row marked changed does not establish that every item was fixed. Use the tracker's existing columns where possible:

`Guide and checked version/date | Exact guide location | Source URL and page/table/recommendation | Observed vs expected | Exact source grade, if applicable | Why it matters | Proposed minimal change | Status | Human verifier and date`

- **Pass:** the compared passage agrees. Record coverage separately from issue rows.
- **Confirmed discrepancy:** both current guide and authoritative source were inspected by a human; exact, material mismatch survives alternative explanations.
- **Needs editor review:** a genuine ambiguity, possible authorised adaptation or unresolved grade/edition question. Say what the editor needs to decide; do not label it an error.
- **Insufficient evidence:** one side was inaccessible, the applicable source/grade could not be determined, or supporting evidence was otherwise inadequate. State what is missing. This is not Pass.
- **Already matches / resolved:** verified against the currently displayed guide and relevant corrective source; do not reopen historical findings unchanged. **N/A** requires a reason.

Prioritise recommendation reversal, changed eligibility, dosage/timing or grade over lower-impact issues. Write the practical impact separately from evidence certainty. Keep one correction record per changed passage, linking all matching notices. Leave the partner’s validity, change and sign-off fields for their reviewers. An authorised human editor owns changes to clinical wording or grades; a second human should verify any recommendation-direction, grade or medication change before release. After an accepted change, recheck the rendered guide and parallel table/algorithm occurrences against the exact source. Report how many guides and sections were inspected and what was not accessible.

AI may help locate potential mismatches where authorised. It does not verify the guide, assign its grade, approve a finding or contact anyone. Record the exact evidence and human determination before counting a finding as confirmed.
