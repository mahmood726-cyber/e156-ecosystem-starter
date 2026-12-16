# Improve PSX design — saved-download verification

**Version:** 20261216T081059Z  
**Scope:** vericiguat reconstruction design, usability and export-integrity verification  
**Human status:** screening, extraction, interpretation and release sign-off remain pending  
**Release status:** research preview; every existing hold is preserved  
**Canonical presentation:** unchanged

## Decision

No design edit was justified. The responsive selector repair remains deployed, the mobile source-to-value trace remains inside the initial viewport and the canonical reconstruction continues to present the clinical question, uncertainty and human-review status clearly. Changing a mature page without a reproduced usability defect would create avoidable risk.

This run instead closed the previous technical verification gap: the top-level page exposed an actual completed browser download path for `inputs.csv`. An independent Python process opened those saved bytes and reproduced the receipt's 4,108-byte length and SHA-256 digest exactly. This is transport-integrity evidence only; it does not validate the clinical extraction or create human sign-off.

## Before and after

| Verification item | Previous run | This run |
|---|---|---|
| Visible export receipt | Pass | Pass |
| Source-payload fixture hash | Pass | Retained |
| Browser download event | Not exposed | Exposed |
| Saved download path | Not exposed | Exposed |
| Independent readback of saved bytes | Not available | Pass |
| Canonical scientific content | Unchanged | Unchanged |

The path itself is deliberately not archived. `download-readback.txt` records only the byte count, digest and result.

## Multi-perspective review

| Perspective | Observation | Result |
|---|---|---|
| Clinician | The clinical question and the distinction between first-event and all cardiovascular deaths remain visible before the methods. | Pass |
| Original author | The reuse route invites investigators to lead a genuine update while retaining responsibility, disclosure and editorial caveats. | Pass |
| Statistician | Fixed Mantel–Haenszel produced `RR 0.897 (0.816–0.985)` and keyboard-compatible restoration returned the canonical random-effects result `RR 0.897 (0.809–0.994)`. | Pass |
| Independent extractor | Both yellow source values and `Table 2 · PDF p. 8` were simultaneously visible in the 360-pixel frame; editing remains explicitly separate from verification. | Pass |
| Mobile accessibility | The 360-, 390- and 768-pixel cards all report PASS. At 360 pixels the trace occupied 505.44–879.22 pixels of a 1,098-pixel viewport with zero horizontal overflow. | Pass |

## Live and source checks

- Responsive cards: PASS at 360, 390 and 768 pixels; each card reported four source links.
- Desktop: 1,363-pixel viewport, zero horizontal overflow, 11 export controls and canonical result visible.
- Immediate evidence: `407 + 447`, `706 + 787` and the page-8 provenance link were all in the initial 360-pixel viewport.
- Pooled report: the public source resolved as a 13-page publisher-version PDF and identifies the Lancet article and DOI. The source warns against redistribution of the full text; this archive includes no page images or PDF bytes.
- ClinicalTrials.gov: the VICTORIA record page returned through the independent link check.
- PubMed reached a browser-verification page and the original-review DOI resolver was unavailable to the independent fetch tool; neither is labelled broken on that evidence alone.

## Export readback

The live receipt displayed:

`inputs.csv · 4108 UTF-8 bytes · SHA-256 55635e17bb52ba5ac99082267ac36d0206a7ffc0f7c048be5003fea1a2a9243d`

The browser then returned the path of the completed top-level download. `verify_saved_download.py` independently read the file and reproduced the same byte count and digest. The previous source-payload-only limitation is therefore closed for this export in this environment.

## Reusable guidance

1. Prefer a top-level export test when an embedded responsive harness does not expose download events.
2. Verify the actual saved file after the browser reports completion; retain the visible receipt and source-payload hash as separate evidence layers.
3. Never describe byte-integrity checks as clinical validation, human verification or release approval.
4. Preserve a mature reconstruction when no reproducible design defect is found.

No outreach was sent. No correspondence, private URL, secret, patient data, restricted source image or copyrighted full text is included.
