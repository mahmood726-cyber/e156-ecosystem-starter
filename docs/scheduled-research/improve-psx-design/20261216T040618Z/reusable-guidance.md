# Reusable PSX design guidance

## Same-origin narrow-layout audit

For a static PSX page, publish a versioned audit page beside the target and render the live reconstruction inside a fixed-width, same-origin iframe. The audit can read the rendered document without modifying it and can report:

1. document-width overflow;
2. elements extending beyond the viewport;
3. undersized buttons, selects, inputs, primary navigation links and review controls;
4. an explicit reminder that visual and keyboard review are still required.

Use 320 CSS pixels as a demanding baseline, then repeat at 360, 390, 768 and desktop widths. Do not count inline citation links as touch controls unless the interface presents them as controls. A classic iframe scrollbar can reduce a 320-pixel frame to a 305-pixel content viewport; record both values rather than silently calling the content width 320.

## Release discipline

- A compiled harness is not a passed mobile test.
- A successful static scan is not human accessibility sign-off.
- Keep the harness versioned and separate from scientific data.
- Do not mutate the target page from the harness.
- Archive the target commit, harness blob and deployment result.
- Read repository metadata and commit to the actual Pages source/default branch; do not infer `main` from convention.

## Propagation candidate

After the vericiguat harness is successfully deployed and visually checked, reuse the pattern for the other PSX reconstruction pages. Do not propagate it before that verification.
