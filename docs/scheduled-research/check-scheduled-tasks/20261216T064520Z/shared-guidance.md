# Shared project guidance — source versions and signed values

## Source-version safeguard

Before classifying a discrepancy or freezing an extraction:

1. Check publisher corrections and errata.
2. Check corrected figures, supplements and online-first versus issue versions.
3. Check registry result-history and revision dates.
4. Preserve the originally inspected source and the current source as separate provenance records.
5. If the current version corrected the issue, label it a resolved historical discrepancy—not a present error.

This safeguard was propagated once to the four active flagship reconstruction tasks without changing their schedules or release gates.

## Signed numerical values

Extraction parsers must accept legitimate signed values, including negative change-from-baseline means. Regression tests should distinguish a leading minus sign from missing or malformed input. A parser-level fix does not validate the clinical source value; source-linked human verification remains separate.

## Status boundaries

Responsive PASS, arithmetic reproduction, source validation, scientific adjudication, human sign-off and release authorization are separate states. Never infer one from another.
