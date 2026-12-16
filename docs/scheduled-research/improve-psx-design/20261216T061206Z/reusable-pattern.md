# Reusable PSX design pattern

**Pattern:** presentation harness selectors must reference the canonical DOM contract.

1. Keep scientific content and audit presentation in separate files.
2. Give the canonical result a stable selector and test the harness against that selector.
3. Show result status immediately at every supported width.
4. Treat responsive PASS, calculation output, provenance visibility, keyboard behaviour and human scientific sign-off as separate checks.
5. Preserve source-to-value traces and explicit release holds when changing presentation code.

Applied here as a one-token selector substitution from `#out` to `#result`; the canonical reconstruction blob did not change.
