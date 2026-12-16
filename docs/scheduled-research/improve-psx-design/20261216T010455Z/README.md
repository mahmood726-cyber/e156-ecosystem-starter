# Improve PSX design — 2026-12-16 01:04:55 UTC

## Outcome

Prepared and committed vericiguat reconstruction **edition 0.5**. The focused change adds an immediately visible verification-status rail beneath the clinical answer:

- source links — visible;
- displayed arithmetic — reproduced;
- search update — incomplete;
- independent human sign-off — pending.

This is a presentation and provenance change only. No source counts, trial data, effect estimates, methods, analytical assumptions, review decisions, release gates or human-verification claims were changed.

## Why this change was supported

The live edition 0.4 page already showed the clinical question, source-to-value links and a human-review warning. A five-perspective review identified one shared comprehension problem:

| Perspective | Need at first glance | Edition 0.5 response |
|---|---|---|
| Clinician | Understand whether the headline is a clinical recommendation | Pending human sign-off remains explicit |
| Original author | See which reconstruction steps are complete versus open | Four concise states separate reproduced arithmetic from open search and review |
| Statistician | Avoid interpreting arithmetic reproduction as full methodological validation | Label is limited to “Displayed arithmetic” |
| Independent extractor | Find source provenance and human-review state immediately | Source-link and sign-off states appear before navigation |
| Mobile/accessibility | Read status without opening details or relying on colour | Semantic labelled list; text states; two- and one-column responsive rules |

## Before and after

Before: edition 0.4 relied on the hero warning and explanatory paragraphs to communicate status.

After: edition 0.5 adds one semantic `ul` with four text-labelled states. At widths below 600 px it is specified as a two-column grid, and below 360 px as a single column. The two unresolved states use text as well as colour.

## Verification actually completed

- Read the previous private coordination record and edition 0.4 public report.
- Inspected the live edition 0.4 page at 1,363 × 936 CSS pixels: document width equalled viewport client width (1,348 px), so no horizontal overflow was present.
- Confirmed the fixed source panel, editable fields, personal review queue and downloads were exposed in the accessibility tree.
- Downloaded and read back `review.json` and `inputs.csv` from the live page. `review.json` declared edition 0.4 and `local self-report only`; all four review checks were false.
- Confirmed static and dynamic external evidence links used `target="_blank"` and `rel="noopener"`.
- Tested the edition 0.5 source transformation: one status list, two export-edition stamps, one footer edition, no stale 0.4 export/footer strings, responsive rules at 600 px and 360 px.
- Confirmed the full `const data` block was byte-identical before and after the transformation.
- Verified canonical source blob `3450c07d1355db3323e19ac222022718e4cc0b2a` at source commit `f440edf6a4b90061c1e450ca9aacac94cc3219d0`.
- Verified the generated-site commit `6181c60e52f38f309c899a878b176d32561d20c0` contains the status rail and edition 0.5 source.
- The build and Pages deployment workflows completed successfully.
- Reopened the public URL after deployment and confirmed the four-item status list is exposed as `Verification status` in the accessibility tree and the footer reads `Working edition 0.5`.
- Confirmed the deployed desktop status rail uses four equal columns, remains within the 1,348 px document width and introduces no horizontal overflow.
- Executed a nine-position keyboard sequence from the first source link through the six navigation links, the pooled-report source and the endpoint selector; every focused element was visible and the order was logical.
- Downloaded and read back edition 0.5 `review.json` (523 bytes) and `inputs.csv` (4,108 bytes). The review export retained all four unchecked self-report fields and `local self-report only`.
- Confirmed static and dynamically generated source links still use `_blank` plus `noopener`.
- Observed no page-origin console errors; browser-extension metadata errors were excluded from the page assessment.

## Holds

- Edition 0.5 is live and verified at the public URL.
- The available browser could not set a true narrow viewport. Responsive behavior is source-checked but not visually certified.
- Independent human scientific verification remains pending.

## Reusable rule

Put a compact verification-status rail beside the first clinical answer, but label only the exact layer that has been checked. “Displayed arithmetic reproduced” must not be shortened to “verified.” Pair every open state with explicit text, not colour alone.

