# Improve PSX design — 2026-12-16 00:08 UTC

Public-safe design and usability checkpoint for the vericiguat reconstruction.

## Scope

This run reviewed the live edition 0.3 from clinician, author, statistician, independent-extractor and accessibility perspectives. No scientific data or analytical choices were changed.

## Confirmed before-change findings

1. The desktop page rendered at 1363 × 936 CSS pixels and retained the explicit `independent sign-off pending` release gate.
2. Eight consecutive keyboard Tab presses produced a logical focus sequence: pooled-report source, explanatory link, then the six section-navigation links.
3. `inputs.csv` and `review.json` both triggered completed browser downloads.
4. External evidence links, including the first pooled-report source, had no `target` attribute. Following one in the same tab could displace session-only screening or extraction work.
5. The personal-review export identified itself as edition 0.2 even though the live footer identified edition 0.3. The general `review.json` export did not contain an edition identifier.
6. A true narrow viewport could not be created by the available browser interface. The existing responsive CSS was inspected, but that is not a rendered mobile verification.

## Focused correction

Edition 0.4 was committed as a presentation- and provenance-only change:

- open every external source in a separate tab with `rel="noopener"`;
- apply the same behaviour to dynamically rendered source links;
- state this behaviour beside the source-to-value interface;
- label both review exports as edition 0.4;
- retain all calculations, source data, release gates and pending-human-verification language.

The canonical source blob was read back successfully. Embedded data, downloadable research files and model code were byte-identical to edition 0.3; the updated browser script passed a syntax check.

The build and Pages workflows subsequently completed successfully. The live page served edition 0.4. Static and dynamically rendered source links exposed `target="_blank"` and `rel="noopener"`; activating the first source created a separate browser tab. Both downloaded review files were read back and identified edition 0.4. Eight-step keyboard traversal remained logical. No page-origin console error was observed; browser-extension metadata errors were excluded from the page assessment.

## Human and release status

AI-assisted design check only. No independent human scientific sign-off, author adjudication, publication permission or clinical recommendation is recorded.

## Commits

- Canonical source: `d7925e33f6181a07a9d6ad9d3fbfff7bb4fb53ef`
- Generated site build: `8094c0280c70e065a811ce68fc4e2a694686a601`
- Canonical blob: `88b9cdb58bb57ed85312e2ccbc52bf7d66a8a587`
- Initial public checkpoint: `f44e0e3405008273319473d76f2effd34fb70bc6`

