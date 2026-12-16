# Reusable PSX regression pattern

Use this small invariant set before changing a reconstruction that already passed design review:

1. Confirm the live page and source blob still match the verified baseline.
2. At narrow widths, require zero horizontal overflow, adequate control sizing and immediate visibility of the source values plus exact provenance.
3. Change the analysis method by keyboard-compatible interaction, verify the new output, then restore and verify the canonical output.
4. On desktop, count the expected source links and export controls and check the canonical result.
5. Trigger one export from the top-level page. When the browser exposes the saved path, independently read the saved bytes and compare byte count and SHA-256 with the visible receipt.
6. Keep receipt, source payload and saved browser file as separate evidence layers.
7. Treat a passing regression as a reason to preserve the page. Do not create cosmetic churn.

Passing these checks supports presentation and transport integrity only. It does not establish complete searching, correct extraction, scientific validity, independent human verification, release readiness or publication eligibility.
