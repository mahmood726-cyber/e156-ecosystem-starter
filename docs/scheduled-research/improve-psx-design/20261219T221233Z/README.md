# Improve PSX design — 19 December 2026

## Outcome

Restored the canonical vericiguat reconstruction after detecting that `reconstructions/vericiguat/index.html` was absent from the current GitHub Pages source tree. The recovery used the exact last-verified canonical blob, so no scientific text, data, analysis, interface logic or release status changed.

## Before and after

| Check | Before | After |
|---|---|---|
| Canonical repository path | missing | restored |
| Canonical blob | unavailable from `main` | `4dd81a1dbd20595b5f42edcc68f448f065810699` |
| Live canonical page | clean deployments could 404 | live title and full reconstruction verified |
| Responsive cards | dependent on missing canonical target | PASS at 360, 390 and 768 px |
| Scientific content | last verified working edition 0.7 | byte-identical working edition 0.7 |

Site recovery commit: `403d67e11241f3ddf990f915138e1ed697a46a3c`.

## Verification

- 360 px: PASS; no page-width overflow; no undersized audited controls; four essential source/landmark links.
- 390 px: PASS with the same audit conditions.
- 768 px: PASS with no page-width overflow.
- The immediate yellow source trace at 360 px remains inside the initial viewport and retains its linked `Table 2 · PDF p. 8` provenance.
- Keyboard-equivalent method selection produced fixed Mantel–Haenszel `RR 0.897 (0.816–0.985)` and restored random-effects `RR 0.897 (0.809–0.994)`.
- The 768 px page exposes 23 external source links and 11 local export controls.
- A live `results.json` export was independently read back as 4,475 UTF-8 bytes with SHA-256 `1fa836d622a0e3f1b2cd1efd31b7d9eef33eb743393561fa672d0a7838f9d9f1`.

## Reusable safeguard

Treat canonical-route existence as a deployment invariant, distinct from interface regression checks. Before declaring a PSX page deployed, verify both the repository path/blob and the live canonical URL. This prevents a responsive audit page from passing against a cached or previously deployed target while the current branch has lost its entry point.

## Holds and human status

- Human screening pending.
- Human extraction pending.
- Human interpretation pending.
- Independent release sign-off pending.
- No outreach authorised by this archive.

This is a public-safe recovery and regression report, not a scientific validation or publication release.

