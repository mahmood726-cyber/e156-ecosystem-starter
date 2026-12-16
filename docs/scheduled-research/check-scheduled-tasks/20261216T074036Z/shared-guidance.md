# Shared guidance propagated in this run

**Status:** additive implementation guidance; no scientific approval.  
**Human status:** no human verification or release sign-off created.

The following fallback was added once to the four active flagship reconstruction tasks: malaria, tuberculosis, atrial fibrillation and M-TEER.

> When the browser cannot expose a downloaded blob or file path, archive the exact source payload separately, verify its UTF-8 byte count and SHA-256 with an independent script, and label this strictly as source-payload verification—not post-download readback or saved-file verification. Do not claim browser-download bytes were independently verified. Preserve true readback as an open test. Apply only where exports exist; preserve every scientific, privacy, release and human-review hold.

This is deliberately narrower than copying a generic instruction to every audit. It addresses a reproduced limitation in the live vericiguat test while preventing a source-payload hash from being misreported as verification of the actual saved download.
