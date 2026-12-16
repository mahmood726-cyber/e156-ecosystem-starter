# Improve PSX design — responsive regression extension

Version: `20261216T050340Z`  
Status: **presentation QA; scientific and release holds preserved**

This version extends the verified 320 px same-origin layout harness to 360, 390 and 768 CSS pixels. It does not alter the canonical vericiguat reconstruction, source data, analytic choices, claims, release gates or human-review status.

The audit matrix checks page-width overflow, actionable control size, essential PSX landmarks, immediate source-link availability and the presence of a calculated result. These are interface checks, not scientific verification.

## Checkpoint

- Static audit: 10/10 checks passed.
- Repository deployment: committed to the verified Pages branch `master` at `40869d00d1dd79d999cda2cb5057c28c64ea19fc`; remote blob `b95b4448d9dda06450918ef8d49ba36aefd7c1f9` matched.
- Repository workflow run 33 completed successfully: tests, build, regenerated index commit and profile push all passed.
- Pages requests at 05:06 and 05:09 UTC: HTTP 404 after one reload and cache-busted rechecks. The canonical edition 0.7 page continued to load. This is recorded as propagation pending, not a passed live test.
- Canonical scientific content: unchanged; blob `4dd81a1dbd20595b5f42edcc68f448f065810699`.

## Human status

Independent scientific verification, the complete search update, author adjudication and release approval remain pending. No human sign-off is inferred from the interface checks.

