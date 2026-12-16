# Reusable PSX interface guidance

Status: live-tested interaction pattern; scientific content remains project-specific.

## Pattern

Place a compact four-state rail near the first clinical result:

1. source visibility;
2. displayed-arithmetic reproduction;
3. search completeness;
4. independent human sign-off.

Make the whole state card a semantic link to the exact source, reproduction, methods or review section. Give each link a complete accessible name, retain visible keyboard focus and preserve a logical source → arithmetic → search → sign-off tab order.

## Evidence boundaries

- A visible source link is not source verification.
- Reproduced displayed arithmetic is not validation of the extraction, model or clinical interpretation.
- A search can be visibly incomplete without weakening the interface.
- Human sign-off remains pending until an identified independent reviewer actually records it.
- Triggering a download is not proof that the exported bytes are complete or correct; parse or hash the payload separately.
- Copy the interaction pattern, never another project's clinical values or evidence states.

## Verification performed

The deployed vericiguat edition 0.6 page exposed all four links, all four fragment destinations worked, and keyboard focus advanced through the four states in the intended order. The reviewer-export control was activated, but the resulting file bytes were not captured in this oversight run. A true narrow viewport was not available.
