# Improve PSX design — responsive result-card repair

**Version:** 20261216T061206Z  
**Status:** LIVE_RESPONSIVE_FIX_VERIFIED  
**Provenance:** scheduled Improve PSX design run; public-safe evidence only  
**Human status:** scientific screening, extraction, interpretation and release sign-off remain pending  
**Release status:** public technical demonstration only; no outreach or publication authorization

## Outcome

The responsive audit harness read obsolete `#out` while the canonical vericiguat reconstruction renders its result in `#result`. The harness now reads `#result`. No scientific data, calculation, interpretation, provenance, human decision, or release gate changed.

- Source repair commit: `f8ea2005f91af0db385da30a941ad6e1092d877b`
- Generated site commit: `cd8e38c816200b2c67803017b4d9dd8acc58dc8c`
- Updated harness blob: `4a40eb6551933fc667764e3b4288f652122699c3`
- Canonical reconstruction blob preserved: `4dd81a1dbd20595b5f42edcc68f448f065810699`
- Build workflow `49732919484`: success
- Pages deployment `49733279713`: success

## Live verification

| Target | Effective viewport | Document | Overflow | Small controls | Source links | Result |
|---|---:|---:|---:|---:|---:|---|
| 360 px | 343 px | 343 px | 0 | 0 | 4 | RR 0.897 (0.809–0.994) |
| 390 px | 373 px | 373 px | 0 | 0 | 4 | RR 0.897 (0.809–0.994) |
| 768 px | 751 px | 751 px | 0 | 0 | 4 | RR 0.897 (0.809–0.994) |

All three visible cards report **PASS**. At 360 px, keyboard selection of Fixed · Mantel–Haenszel produced `RR 0.897 (0.816–0.985)`; Home restored Random effects · DL and `RR 0.897 (0.809–0.994)`.

The immediate yellow source-to-value trace remains visible at 360 px on the unchanged canonical blob. Its source panel begins at 505 px and ends at 879 px within a 1,098 px frame. The first source link resolves to the VICTORIA publication DOI.

A local `inputs.csv` export produced a visible receipt for 4,108 UTF-8 bytes, SHA-256 `55635e17bb52ba5ac99082267ac36d0206a7ffc0f7c048be5003fea1a2a9243d`. The browser receipt was verified; downloaded bytes were not independently read back.

## Five-perspective review

- **Clinician:** clinical question and model-dependent uncertainty remain immediate.
- **Author:** the harness reports the canonical result, not a false unavailable state.
- **Statistician:** random and fixed models remain keyboard-switchable with distinct outputs.
- **Independent extractor:** yellow source-linked values and DOI provenance remain visible.
- **Mobile accessibility:** no horizontal overflow, undersized controls or missing source links at tested widths.

## Holds and limits

No search update, screening adjudication, extraction verification, human sign-off, release authorization or outreach occurred. PASS describes only the listed presentation checks. Existing scientific and release holds remain.

- [Live responsive matrix](https://mahmood726-cyber.github.io/reconstructions/vericiguat/audits/20261216T050340Z/responsive-matrix.html)
- [Live vericiguat reconstruction](https://mahmood726-cyber.github.io/reconstructions/vericiguat/)
