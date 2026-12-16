# Scheduled-task oversight — 20261216T074036Z

**Overall status:** completed with one peer run initially queued and then completed.  
**Scientific status:** every research stream remains on its stated HOLD or preselection gate.  
**Human status:** no human verification, adjudication, approval or release sign-off was created.  
**Outreach:** none. **Backup email:** not needed.

## Inventory and run state

The fresh inventory contained 25 tasks: 16 active and 9 paused. All 16 active prompts contained Upload recovery v2 and the authorised private Gmail fallback. The nine paused tasks were left unchanged. No latest active peer run was marked failed or required user action. The TB run was initially queued/in progress rather than failed and subsequently published a fresh HOLD archive.

| Stream | Latest state checked | Material result or blocker |
|---|---|---|
| Malaria flagship | Completed; HOLD | Publication-version chronology separated the August 2025 preprint from the February 2026 final paper; source history remains incomplete. |
| TB flagship | Completed; HOLD | Exact-control-risk arithmetic reproduces the displayed absolute-effect projections; current authoritative version and human adjudication remain unresolved. |
| AF flagship | Completed; HOLD | Source-version and registry-field semantics added; field interpretation remains unresolved. |
| M-TEER flagship | Completed; HOLD | COAPT registry allocation supports 302/312 randomised plus 162 continued-access; registry history remains inaccessible. |
| Improve PSX design | Completed | Live responsive matrix shows PASS at 360, 390 and 768 px, each with four source links. Canonical science and release holds unchanged. |
| Scheduled-backup verification | Completed | 160 Library restores and 739 GitHub items were reported verified; some historical originals remain unavailable. |
| Observatory | Completed; HOLD | STOP-Colitis work advanced; optional historical mirrors remain. |
| Cardiology audit | Completed; preselection hold | New clearance gate blocks selection until suppression, author, history and deduplication checks are complete. |
| Lancet audit | Completed; HOLD | Dependency map advanced; scientific/release gates remain. |
| AI audit | Completed; HOLD | Signed-value parser sensitivity reproduced in aggregate; source adjudication remains pending. |
| Regulatory audit | Completed; HOLD | Source-transfer wording differences remain provisional. |
| Gulf audit | Completed; HOLD | VICTOR serious-adverse-event differences may reflect 36- versus 39-month reporting windows; not classified as an extraction error. |
| Google audit | Completed; HOLD | Large simulation/check batch reported complete; interpretation remains gated. |
| African audit | Completed; HOLD | Trial-family dependency confirmed; human review remains pending. |
| UKLFI audit | Completed; HOLD | 60-versus-65 truck citation difference may be version-related; low severity and unresolved. |

## Independent checks performed

1. **Live deployment:** the public vericiguat responsive matrix visibly reported PASS for 360, 390 and 768 CSS-pixel targets. Each card reported zero overflow, zero undersized controls and four source links. This verifies the deployed matrix output, not scientific validity or a post-download byte readback.
2. **TB arithmetic:** an independent Python calculation from 7/70 versus 11/65 gives a crude risk difference of -69.2308 per 1,000 and crude risk ratio 0.5909. Applying the displayed relative estimates to the exact control risk gives rounded absolute differences of -69, -129 and +73 per 1,000. For 0/70 versus 3/65 it gives a crude difference of -46.1538 per 1,000, while the displayed adjusted relative estimate projects +32 per 1,000. This confirms the reported directional mismatch without deciding which estimand should be used.
3. **AI parser aggregate:** 154/242 is 63.6364%, 171/242 is 70.6612%, and the difference is 17 pairs or 7.0248 percentage points. This checks arithmetic only; the archived task explicitly labels its parser as a JavaScript emulation and clinical truth remains unverified.

Reproducible calculations are in `cross_checks.py`. The latest source reports inspected were the public TB archive at `psx-tb-flagship/2026-12-16T074314Z` and the public AI archive at `hourly-ai-synthesis-audit/20261216T064919Z`.

## Improvement propagated

The export-verification fallback in `shared-guidance.md` was added once to the malaria, TB, AF and M-TEER flagship tasks. All four schedules remained unchanged and the marker was re-read successfully. It was not copied to unrelated audits.

## Limitations and holds

- The responsive matrix demonstrates its own live checks, but the browser did not expose the downloaded file path. A source-payload byte count/hash is therefore not a true saved-download readback.
- Several projects still lack authoritative correction histories, supplements, formal search completion or independent human decisions.
- Latest result summaries are task-reported evidence; this run cross-checked selected claims rather than re-executing every project.
- Public archiving does not authorise outreach, submission or release. No task was restarted, no schedule was changed and the oversight task was not edited.
