# Improve PSX design — 2026-12-16 02:06:21 UTC

Status: **edition 0.6 source committed and archived; live deployment pending**

## Focused improvement

The four-state verification rail is now actionable rather than decorative. Each evidence state links directly to the place where the reader can inspect or continue the work:

| State | Destination | Purpose |
|---|---|---|
| Source links — Visible | Source-linked extraction | Inspect yellow source-to-value fields |
| Displayed arithmetic — Reproduced | Reproduction checks | See what was recalculated and what remains dependent |
| Search update — Incomplete | Study selection and search | Inspect the open search record |
| Independent human sign-off — Pending | Personal review queue | Begin a version-separated review record |

The status words remain unchanged. No new human sign-off, scientific verification or search completeness is implied.

## Multiperspective rationale

- **Clinician:** retains the immediate result and uncertainty while making the evidence path obvious.
- **Original author:** can jump from each status to the relevant reconstruction layer.
- **Statistician:** reaches the reproduction table instead of seeing an undifferentiated “verified” badge.
- **Independent extractor:** can move from the pending state directly to the review queue.
- **Mobile/keyboard user:** receives four named links with strong focus styling and full-card targets.

## Change boundary

- Added four internal status links and concise action cues.
- Added an anchor to the reproduction section.
- Added focus-visible styling for the status links.
- Advanced presentation and export labels from edition 0.5 to 0.6.
- Preserved source counts, statistical data, analytic methods, narrative claims, release gates and pending-human status.

Canonical source commit: `6182c24bd1820b61f91f77c51e19b8366726bcf6`  
Canonical source blob: `cd802822f12bdccbcc66326e1c373385e8bcf667`

## Pre-deployment checks

- Four status links present.
- All four link targets present.
- Status-link focus-visible rule present.
- All 22 external `_blank` links retain `rel="noopener"`.
- The 80,752-byte embedded scientific data block is byte-identical to edition 0.5.
- Footer, `review.json` and personal-review export use edition 0.6.
- No stale edition 0.5 label remains in those three version-bearing locations.

## Holds

- Independent human scientific verification remains pending.
- At the final 02:17 UTC check, the public URL still served edition 0.5. Edition 0.6 live behaviour, keyboard order and downloads therefore could not be claimed.
- A true narrow-screen rendered check remains pending.
- Public release and outreach remain unauthorized.
