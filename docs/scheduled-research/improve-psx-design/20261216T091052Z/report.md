# Improve PSX design — regression verification

**Version:** 20261216T091052Z  
**Scope:** vericiguat reconstruction design, usability, provenance and export integrity  
**Human status:** screening, extraction, interpretation and release sign-off remain pending  
**Release status:** research preview; all existing holds are preserved  
**Canonical presentation:** unchanged

## Decision

No design edit was justified. The site repository head, canonical reconstruction blob and responsive-matrix blob are unchanged from the previous verified run. The live interface reproduced every material invariant tested below. Changing the presentation again would create cosmetic churn without addressing a reproduced problem.

## Multi-perspective review

| Perspective | Recheck | Result |
|---|---|---|
| Clinician | Clinical question, event-definition contrast, time-to-event caveat and uncertainty | Clear; no recommendation or significance-only claim introduced |
| Original author | Source route, factual status labels, invitation to reuse prior work and correction-versus-update distinction | Preserved |
| Statistician | Random-effects default, fixed MH comparison, modified Hartung–Knapp warning and method restoration | Correct live output restored after interaction |
| Independent extractor | Yellow source values, editable target fields, exact page provenance and pending sign-off language | Visible without interaction at 360 px |
| Mobile/accessibility | Responsive cards, overflow, control sizing, keyboard select interaction and initial evidence trace | Passed at all tested widths |

## Live regression evidence

The deployed responsive audit matrix displayed:

- `360 px · PASS` — viewport 343 px, document 343 px, overflow 0, small controls 0, source links 4;
- `390 px · PASS` — viewport 373 px, document 373 px, overflow 0, small controls 0, source links 4;
- `768 px · PASS` — viewport 751 px, document 751 px, overflow 0, small controls 0, source links 4.

At 360 px, the yellow trace occupied vertical positions 505.44–879.22 in a 1,098 px viewport. Both `407 + 447` and `706 + 787` were present, together with `Table 2 · PDF p. 8`; page width and document width were both 343 px.

Keyboard-compatible method selection produced fixed Mantel–Haenszel `RR 0.897 (0.816–0.985)`. Restoring random effects returned `RR 0.897 (0.809–0.994)`. The 768 px view retained zero horizontal overflow, 37 links, all 11 export controls and the canonical result.

## Export verification

A fresh top-level `results.json` export generated this visible receipt:

`Local export created · results.json · 4475 UTF-8 bytes · SHA-256 1fa836d622a0e3f1b2cd1efd31b7d9eef33eb743393561fa672d0a7838f9d9f1.`

The browser exposed the completed download path. Independent filesystem readback found 4,475 bytes and the same SHA-256. This verifies saved-file transport integrity only. It does not verify the scientific contents or create human sign-off.

## Source links

The immediate page-8 source link remains present in all responsive frames. The linked pooled report resolved as a 13-page publisher-version record and identifies the article DOI `10.1016/S0140-6736(25)01682-4`. PubMed and ClinicalTrials.gov hrefs remain present in the live page; external automated fetches encountered their current browser-check pages, so this run does not overstate end-to-end resolution for those two services.

## Source and deployment provenance

- Site repository head: `cd8e38c816200b2c67803017b4d9dd8acc58dc8c`
- Canonical reconstruction blob: `4dd81a1dbd20595b5f42edcc68f448f065810699`
- Responsive matrix blob: `4a40eb6551933fc667764e3b4288f652122699c3`
- Live matrix: `https://mahmood726-cyber.github.io/reconstructions/vericiguat/audits/20261216T050340Z/responsive-matrix.html`
- Live reconstruction: `https://mahmood726-cyber.github.io/reconstructions/vericiguat/`

## Reusable decision

The regression bundle in this archive is the reusable output: check the smallest set of clinically meaningful invariants, verify an actual browser-saved export when possible, and leave the canonical page alone when those checks pass. This pattern can be adopted by the other PSX projects without transferring vericiguat data.

## Preserved limitations and holds

- Full independent search and screening are incomplete.
- Independent source extraction and clinical interpretation remain pending.
- Self-reported review controls do not constitute verification.
- No author adjudication or clinical recommendation is recorded.
- This archive does not authorize outreach, release, submission or publication.

No correspondence, confidential material, patient data, private links or copyrighted full-page images are included.
