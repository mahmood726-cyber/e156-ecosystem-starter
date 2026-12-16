# Improve PSX design — 16 December 2026 03:03:43 UTC

Status: **edition 0.7 source, deployment and two representative export receipts verified**

## Focused improvement

Exports now produce an immediate, accessible local receipt containing:

- the exact filename;
- the UTF-8 byte count;
- a SHA-256 digest calculated from the exported bytes; and
- an explicit reminder that exporting does not sign off or submit the review.

The worksheet buttons now wrap as a flex group rather than relying on right margins, improving narrow-layout behaviour without changing any scientific content.

## Why this matters

Previously, selecting a download produced no on-page confirmation. A reviewer could not readily tell whether the action had fired, which file was prepared or whether two independently saved files were byte-identical. The new receipt makes the local export auditable while preserving the distinction between an export, a self-report and independent verification.

## Change boundary

- Added two polite live regions: one for personal-review exports and one for the reviewer worksheet.
- Added deterministic MIME assignment for JSON, CSV, Markdown and Python files.
- Added browser-side UTF-8 byte counting and SHA-256 calculation.
- Added wrapping and consistent spacing for the worksheet button group.
- Advanced presentation and export labels from edition 0.6 to 0.7.
- Preserved source counts, statistical data, analytic methods, narrative claims, search status, release gates and pending-human status.

Canonical source commit: 1a25794626184ecda764a0ddfc507d9e0e7c593a  
Canonical source blob: 4dd81a1dbd20595b5f42edcc68f448f065810699

## Source checks

- Embedded scientific data block remains byte-identical: 80,752 bytes.
- Complete inline script compiles successfully in V8.
- All 33 HTML IDs are unique.
- All 22 external blank-target links retain rel=noopener.
- Ten static downloadable files were parsed from the embedded file bundle.
- Two export receipt live regions are present.
- One shared export function serves both worksheet and personal-review downloads.
- Representative payload byte counts were independently calculated for CSV, JSON, Markdown and Python outputs.

## Deployment and export checks

The first cache-busted live check still served edition 0.6. After the GitHub Pages build completed, a fresh reload served edition 0.7 (`source-trace-3`) with both polite status regions. Two representative exports were then downloaded and independently hashed:

- `review.json`: 523 UTF-8 bytes; SHA-256 `dff3469985dffbbdca3055e56a36a9a9a1413001bb1e045a6a9e74487de51437`.
- `psx-personal-review.json`: 71 UTF-8 bytes; SHA-256 `b172c5e7695731820c1fd455b6b79f1830747421ebbd5ef17c36fd8fdd1a557b`.

For both files, the downloaded byte count and independently calculated digest matched the live receipt exactly. The next keyboard target after the personal export control was the retrospective protocol/search disclosure, confirming continued sequential keyboard navigation. All 23 live external blank-target links retained `rel=noopener`.

## Holds

- A true narrow-screen rendered check remains pending.
- Independent human scientific verification remains pending.
- Public release, submission and outreach remain unauthorized.
