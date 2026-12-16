# Reusable PSX deployment and export guidance

Status: public-safe design guidance; not scientific verification or release approval.

1. Verify the repository's actual Pages/default branch before claiming deployment. Do not assume `main`; the vericiguat site publishes from `master`.
2. Use a same-origin, versioned iframe harness for narrow-layout checks. Record both outer iframe width and effective content viewport width, because classic scrollbars can reduce the latter.
3. Treat inline citations separately from actionable touch targets when auditing 44×44 px controls.
4. For every reviewer export, calculate the UTF-8 byte count and SHA-256 digest from the exact bytes downloaded. Provide a saved-file readback control where feasible.
5. State explicitly that a receipt verifies file integrity only: it is not scientific validation, independent human sign-off, submission or release approval.
6. Preserve source data, analytic choices, release gates and human-review status while making interface changes.
7. Before broad design propagation, extend regression checks beyond 320 px to 360, 390 and 768 px and repeat keyboard, interaction, download and source-link tests.
