# Improve PSX design — recovery checkpoint

Version: 20261215T220457Z  
Task: improve-psx-design  
Status: HOLD — design committed, public deployment stale  
Human status: no independent human screening, extraction, statistical sign-off or author adjudication recorded  
Contact status: no outreach authorised or performed by this archive

## Canonical reconstruction

- Repository: `mahmood726-cyber/mahmood726-cyber.github.io`
- Path: `reconstructions/vericiguat/`
- Design commit: `c067a2f6388973c9a7f56f805071fcdee83e14e1`
- Tested page blob: `aef8d11f74a1cd2b681f0ed4bd6b7475323c1bf5`
- Live URL: <https://mahmood726-cyber.github.io/reconstructions/vericiguat/>

At the checkpoint, GitHub contained the improved page while the public URL still served working edition 0.1. The design workflow remains on hold for author-facing release until deployment and rendered mobile checks pass.

## Focused design change

The first screen now presents the clinical question and immediately traces the two cardiovascular-death definitions to their source components:

- first event: 407 + 447 = 854
- all cardiovascular deaths: 706 + 787 = 1,493

The source-to-value fields identify trial, endpoint, arm, denominator and original value for assistive technology. Edited values receive a distinct state and never replace the displayed source transcription. Human verification remains explicitly pending.

## Files in this checkpoint

- `index.html` — exact tested standalone page
- `improve.py` — deterministic transformation from the previous standalone edition
- `test.cjs` — interaction, calculation, accessible-name and download-payload checks
- `layout.py` — static anchors, headline sums, fallback values and measured-width checks
- `validation.txt` — observed results and limitations
- `manifest.json` — public provenance and canonical data/code blob inventory

## Reusable PSX pattern

Place one fixed source comparison before editable analysis controls. Display a labelled source count, a visible yellow line and a derived value. Keep source evidence, user-edited scenarios and human decisions separate. Accessible input names should include trial, endpoint, arm, denominator and original count. A status box should say whether inputs match the source, were edited or are invalid.

## Exclusions

This checkpoint contains no correspondence, contact lists, credentials, patient data, private links, restricted full pages or private operational notes. It does not constitute publication, outreach, author confirmation or human sign-off.
