# Five-perspective design review

## Clinician

The clinical answer is now visible beside the source-definition issue. The note prevents a crude risk ratio from being mistaken for the published time-to-event hazard ratio.

## Original author

The wording distinguishes a sensitivity analysis from the published model and avoids implying error, adjudication or author confirmation.

## Statistician

Both point estimates and complete 95% intervals are shown. The unchanged underlying counts independently reproduce the displayed rounded values. No significance-only interpretation was added.

## Independent extractor

The new deck is downstream of the existing fixed source trace. It does not alter editable inputs, reviewer decisions or verification status.

## Mobile and accessibility

The deck uses semantic `dl`, `dt` and `dd` elements with an accessible label. It is a three-column grid on wider screens and stacks to one column at 600 px. Forced-colour and focus styles remain intact. Rendered narrow-screen verification remains a release hold until the deployed page can be inspected at target widths.
