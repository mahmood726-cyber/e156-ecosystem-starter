# Verification record

## Live PSX edition 0.4

Checked at `https://mahmood726-cyber.github.io/reconstructions/vericiguat/?oversight=20261216T003950Z`.

Observed in the rendered page:

- `Working edition 0.4` present.
- `independent sign-off pending` present.
- `External sources open in a new tab so this page stays open.` present.
- Static `Table 2 · PDF p. 8` link: `target="_blank"`, `rel="noopener"`.
- Dynamic `VICTORIA · Phase 3 ↗` link: `target="_blank"`, `rel="noopener"`.

The page was marked as the deliverable tab after checking.

Source/deployment chain already reported and rechecked against the private coordination record:

- canonical source commit: `d7925e33f6181a07a9d6ad9d3fbfff7bb4fb53ef`
- canonical source blob: `88b9cdb58bb57ed85312e2ccbc52bf7d66a8a587`
- generated-site commit: `8094c0280c70e065a811ce68fc4e2a694686a601`
- public design-verification archive: `6c5ea5f17e9d8eb862549068edf580e5fb2da839`

## Prompt safeguards

- Upload recovery v2 present on all 16 active tasks.
- Restricted private Gmail fallback present on all 16 active tasks.
- Paused tasks left unchanged.
- No unresolved required upload failure found; no fallback email sent.

## Propagation check

The current TB interactive HTML was inspected at commit `575c392a3387f3d43244ddc1a672f16d020687b2`. It contained editable scenario state and an external paper link without a separate browsing context. The active TB prompt was therefore updated once with the tested edition 0.4 session-safety/export rule. The automation update response reported success, retained the existing schedule, and set the next occurrence to 01:39 UTC.

