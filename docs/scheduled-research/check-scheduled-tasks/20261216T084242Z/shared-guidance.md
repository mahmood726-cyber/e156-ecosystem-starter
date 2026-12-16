# Shared saved-download readback pattern

**Oversight version:** 20261216T084242Z  
**Propagation:** appended once to the four active flagship reconstruction prompts  
**Scope:** export transport verification only

Where an export exists:

1. Test it from the top-level page if an embedded harness does not expose a download event.
2. Wait for browser download completion.
3. Obtain the actual saved-file path when the browser makes it available.
4. Independently read the saved bytes.
5. Compare byte count and SHA-256 across the visible receipt, source payload and saved browser file.
6. Report the three layers separately.
7. If the saved path is unavailable, use the existing fallback and do not claim saved-file verification.

Passing this check supports only transport integrity. It does not establish statistical correctness, scientific validity, independent human sign-off, release readiness, submission readiness or publication eligibility. Topic-specific privacy, correspondence, scientific and release holds remain controlling.
