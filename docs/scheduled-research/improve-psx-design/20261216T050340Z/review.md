# Five-perspective review

Status: design review only; human scientific verification pending.

| Perspective | Question | Finding | Action this version |
|---|---|---|---|
| Clinician | Is the clinical question and uncertainty visible before technical detail? | Yes in edition 0.7: the question, alternate death definitions, crude RR change and caveat appear on the first screen. | Preserve unchanged; audit landmark `.hero h1` and calculated `RR` output. |
| Original author | Are differences framed as reconstruction and sensitivity, rather than adjudicated error? | Yes: source transcriptions, crude binary limitations and missing author adjudication are explicit. | Preserve text and release gates; no scientific copy edits. |
| Statistician | Can the displayed output be distinguished from the published time-to-event model? | Yes: the page labels the interactive result as a crude risk ratio and separately gives the published hazard ratio. | Audit that `#out` produces an RR at every breakpoint; no model changes. |
| Independent extractor | Are yellow source values, source links and review controls immediately discoverable? | Yes: linked values and source-to-field lines remain in `#source`; the personal review queue and exports remain present. | Audit `#source`, `#review`, `#downloads` and external source links. |
| Mobile accessibility | Does the page remain operable at common phone/tablet widths? | Previously verified only at 320 px; 360, 390 and 768 px were untested in a reusable harness. | Added a three-width, same-origin audit matrix with immediate status cards, overflow and 44×44 px control checks. |

## Before and after

| Before | After |
|---|---|
| One verified 320 px harness | One 320 px harness plus a new 360/390/768 px matrix |
| Width and touch checks at one breakpoint | Width, touch, PSX landmark, source-link and calculated-output checks at three additional breakpoints |
| Maintainer had to inspect a single result page | Three summary cards appear at the top immediately, while each live frame remains available for visual and keyboard review |

The matrix is reversible and isolated from the canonical reconstruction. It does not certify usability, accessibility, scientific correctness or human verification.
