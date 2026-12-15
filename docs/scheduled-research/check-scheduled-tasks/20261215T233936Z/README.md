# Scheduled-task oversight — 2026-12-15 23:39 UTC

Public-safe operational summary for the Synthesis scheduled-research programme.

## Snapshot

- Tasks visible: 25
- Active: 16
- Intentionally paused: 9
- Active tasks with a completed latest run after the final status refresh: 14
- Active tasks in progress after the final status refresh: 1 (this oversight task)
- Active tasks awaiting their first scheduled run: 1 (`Verify scheduled GitHub backups`; next planned run 2026-12-16 03:44 UTC)
- Failed or `no_update` runs in the available active-task histories: 0
- Latest results requesting user action: 0

All 16 active task prompts contained both **Upload recovery v2** and the restricted owner-only Gmail fallback. No prompt additions were needed. Paused tasks were not edited or restarted. No schedules were changed and no email was sent.

## Material checks

1. **Vericiguat design deployment.** The live page now serves working edition 0.3. A browser test changed the VICTORIA vericiguat CV-death count from 414 to 415; the displayed random-effects result changed from `RR 0.897 (0.809–0.994)` to `RR 0.898 (0.808–0.998)`. `Restore source` returned the value to 414. The page still states that independent human review/sign-off is pending.
2. **Propagation check.** The previously shared `source / edited / invalid` state pattern and export safeguards are present in the newest AF and TB work. No duplicate prompt append was made.
3. **Durability.** Latest reviewed tasks reported verified GitHub saves. Library access failures in some runs were optional-mirror failures after a durable GitHub save, not unresolved required-upload failures. The private Gmail fallback therefore did not trigger.
4. **Scientific release gates.** Human verification remains pending across the reconstructed analyses. No public archive entry is an author adjudication, human sign-off, clinical recommendation or permission to contact authors.

## Notable latest progress

- **TB:** 45/45 regression checks, 254 scenario JSON payloads checked and 6/6 research files archived; 0 human-confirmed extractions. The run reports that early discontinuation accounts arithmetically for 39 of the 40-event net difference in the composite unfavorable outcome. This remains an AI-assisted source reconciliation pending independent human verification.
- **AF:** added semantic replay protection so recalculating a hash cannot mask an invalid historical decision; reported test sets passed (13/13 cryptographic/contract, 14/14 integration, 12/12 source/export). Human approvals remain 0.
- **M-TEER:** added COAPT mortality-ascertainment evidence in version 0.25.
- **Malaria:** the run that was in progress at the initial snapshot completed without a failure flag. It reported two EFFORT genotyping reconciliation flags: arm-level PCR-confirmed counts sum to 85 while the publication reports 86 paired samples, and 78/86 recalculates to 90.7% rather than the printed 90.6%. These are AI-assisted checks with human-approved results still at 0; the one-count difference may reflect different sampling or analytical eligibility.
- **Vericiguat:** edition 0.3 adds the visual answer deck (+639 later CV deaths; crude RR 0.910→0.897; 95% interval 0.800–1.035→0.809–0.994) while retaining explicit limitations and pending-human-review status.
- **African audit:** latest run reported seven reconciled rows and two corrections/clarifications, with public and private storage completed.

## Holds and next checks

| Item | Status | Required next step |
|---|---|---|
| Vericiguat desktop deployment | Verified | Continue monitoring deployment drift |
| Vericiguat narrow/mobile rendering | Not re-rendered in this run | Perform a true narrow-viewport visual test |
| Vericiguat human verification | Pending | Independent screening, extraction and interpretation review |
| `Verify scheduled GitHub backups` | Awaiting first run | Check its first execution after 03:44 UTC |
| Malaria flagship | Completed after initial snapshot | Human/source reconciliation remains pending |

## Provenance

The classification is based on the automation service's visible task records, latest results and available run histories, with a final malaria status refresh after the initial timestamp. Commit references in `verification.md` were reported by the originating tasks or directly checked. This archive excludes correspondence, private links, secrets, patient data and restricted source material.

