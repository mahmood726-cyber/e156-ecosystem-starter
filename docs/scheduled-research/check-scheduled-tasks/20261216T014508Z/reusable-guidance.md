# Reusable PSX verification-status rail

Use this pattern only when the exact states are supported by current project evidence.

## Placement

Place a compact status rail close to the first clinical result, after the result and its shortest interpretation. The reader should not need to scroll to learn what is complete and what remains open.

## Four separate states

1. **Source links** — report whether source links are visibly available and functional.
2. **Displayed arithmetic** — report whether the displayed calculation has been independently re-executed to the stated precision.
3. **Search update** — report complete, incomplete or not started; never infer completeness from a prior review.
4. **Independent human sign-off** — report pending unless a real, version-bound human verification record exists.

Do not merge these into a single “verified” badge. Arithmetic reproduction does not establish source correctness, search completeness or clinical validity.

## Accessibility and safety

- Use semantic list or grouped content with an accessible name.
- Express every state in text; colour is secondary.
- Keep warning/pending states visually distinct without implying failure.
- Test desktop overflow, narrow rendering when the environment permits, logical keyboard order and visible focus.
- External source links that open a new tab should preserve the working page and use `noopener`.
- Test every download/export payload and include the working edition or version in exported review state.

## Scientific guardrails

- Populate states from evidence, not aspiration.
- Never copy project-specific values into another reconstruction.
- Preserve release gates, uncertainty labels and pending-human status.
- A reviewer’s local self-report is not independent sign-off unless identity, version binding and adjudication requirements are satisfied.
- If a state cannot be verified, say so rather than hiding the rail or using a positive default.
