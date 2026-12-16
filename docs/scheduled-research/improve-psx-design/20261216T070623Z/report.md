# Improve PSX design — verification report

**Version:** 20261216T070623Z  
**Scope:** vericiguat reconstruction design/usability and export integrity  
**Human status:** independent scientific source review and sign-off remain pending  
**Release status:** research preview; existing release holds preserved  
**Provenance:** live site and repository source checked on 16 December 2026

## Decision

No canonical presentation change was made. The previous responsive-harness selector defect is fixed and deployed. This run did not reproduce a material clinician, author, statistician, extractor, keyboard, or mobile usability defect. Cosmetic churn would add risk without improving comprehension.

## Checks

| Perspective | Check | Result |
|---|---|---|
| Clinician | Clinical question and uncertainty are visible before methods | Pass |
| Author | Research-preview status, reuse route, and pending human work remain explicit | Pass |
| Statistician | Random-effects output, fixed Mantel–Haenszel output, and restoration are distinct | Pass |
| Independent extractor | Yellow source values, source link, editable extraction fields, and pending sign-off remain distinct | Pass |
| Mobile accessibility | 360, 390, and 768 px cards report PASS; no horizontal overflow or undersized audited controls | Pass |
| Keyboard | Random → fixed MH → random restoration | Pass |
| Desktop | 1363 px viewport, no horizontal overflow, 11 export buttons, canonical random-effects result visible | Pass |
| Export | Browser receipt created for `inputs.csv` | Pass |
| Independent fixture | Canonical source payload independently extracted and hashed | Pass |
| Download readback | Browser download event/path exposed for byte-for-byte post-download readback | Not available |

## Exact observations

- Responsive cards: 360, 390, and 768 px all PASS.
- 360 px immediate yellow trace: top 505.44 px, bottom 879.22 px in a 1098 px viewport; two yellow values and the provenance link were visible; horizontal overflow 0.
- Canonical random-effects result: `RR 0.897 (0.809–0.994)`.
- Keyboard fixed Mantel–Haenszel result: `RR 0.897 (0.816–0.985)`; random result restored.
- Browser receipt: `inputs.csv`, 4108 UTF-8 bytes, SHA-256 `55635e17bb52ba5ac99082267ac36d0206a7ffc0f7c048be5003fea1a2a9243d`.
- Independent fixture: the same byte count and SHA-256 were reproduced with `verify_export.py`.
- Pooled-report PDF source resolved as a 13-page publisher-version record. DOI, PubMed, and ClinicalTrials.gov links remain present; automated link opening was partly limited by resolver/browser-verification pages.

## Limitation

The cloud browser confirmed the visible export receipt but did not expose the blob download as a downloadable event or file path. Therefore the saved browser file itself was not independently read back. The archived fixture validates the exact canonical source payload, not the browser's final persisted file.

## Reusable guidance

1. Keep the yellow source-to-value trace inside the initial mobile viewport.
2. Keep analytic method changes keyboard-reversible and restore the canonical state after testing.
3. Pair every local export with byte length and SHA-256, but distinguish source-payload verification from post-download readback.
4. Do not change a mature public reconstruction unless a reproducible defect or clearly useful improvement is demonstrated.

No outreach was sent. No private, sensitive, restricted, or patient material is included.
