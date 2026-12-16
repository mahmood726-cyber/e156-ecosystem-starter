# Scheduled-task oversight — 2026-12-16 00:39:50 UTC

## Scope and status

Public-safe oversight snapshot of the user's scheduled research tasks. This is an operational verification record, not approval to publish a manuscript, contact authors, or release material held for human review.

- Visible tasks: **25**
- Active: **16**
- Intentionally paused: **9**
- Active tasks with a completed latest run at the final snapshot: **14**
- Active tasks currently in progress: **1** (this oversight task)
- Active tasks awaiting their first scheduled run: **1** (Verify scheduled GitHub backups; first planned run after 03:44 UTC)
- Failed or `no_update` records found in the available active histories: **0**
- Latest active results marked as requiring user action: **0**

All 16 active prompts contained Upload recovery v2 and the restricted private Gmail fallback. The nine paused tasks were left unchanged. No schedule was changed and no paused task was restarted.

## Material checks

1. **Improve PSX design:** live vericiguat edition 0.4 was independently re-opened and checked. The page states that independent sign-off is pending; the source-retention note is visible; and both a static paper link and a dynamically rendered trial link use a separate browsing context with `rel="noopener"`.
2. **PSX AF Flagship:** latest completed work added an OCEAN missing-data sensitivity analysis while retaining the human-review and final-meta-analysis holds.
3. **PSX Malaria Flagship:** the 00:36 run completed with a corrected v0.3 reviewer-ledger importer, 15/15 validation assertions, and zero human-approved results. Its scientific HOLD remains.
4. **Hourly Synthesis Observatory:** the latest simulation batch used 200,000 draws across two model settings; it is explicitly an independent JavaScript analysis, not an exact reproduction of the unavailable original R implementation.
5. **PSX flagship PMC paper:** version 0.26 added MITRA-FR survival-risk-table reconciliation questions, explicitly not confirmed errors; human verification and exact source reconciliation remain pending.
6. **Hourly Cardiology Synthesis Audit:** access to all three AF supplements was recovered, but the historical suppression and protocol-registration questions remain unresolved.
7. **PSX TB Flagship:** iteration 25 completed during this oversight run with a new numerical gate, 43/43 checks and 508/508 scenario JSON/CSV payload validations. Human-confirmed extractions remain zero; the gate is not yet integrated end to end.

## Focused propagation

The live edition 0.4 session-safety pattern was added once to the active **PSX TB Flagship** instructions because its current interactive page has editable, session-only scenarios and its external evidence link still replaced the working page. The additive instruction requires external evidence to open separately with `noopener`, a plain-language source note, edition/version stamping in review/state exports, and downloaded-payload readback. It does not alter scientific, privacy, release or human-verification gates and was not copied to noninteractive tasks.

## Holds and limitations

- Independent scientific sign-off remains pending wherever a project labels it pending.
- True narrow-screen rendered testing of vericiguat edition 0.4 remains the principal design hold.
- Several research tasks remain blocked by unavailable supplements, original analysis code, registry/search access, or unresolved protocol/search completeness.
- An in-progress status does not prove worker liveness; it records only the scheduler state observed here.
- Available run history is not an external replication of every scientific claim made by each task.

## Upload recovery

No unresolved required upload failure was found. Optional Library failures occurred only after verified GitHub persistence in some originating tasks, so the private Gmail fallback was neither required nor used.

