# Reusable PSX session-safety guidance

Apply this pattern only to interactive evidence pages that can contain unsaved or session-only work.

1. Open external evidence in a separate browsing context and use `rel="noopener"`.
2. Tell the reader in plain language that external sources open separately so the working page remains available.
3. Apply the same behavior to both static and dynamically generated evidence links.
4. Stamp the current page edition/version into every downloaded review, state or reconciliation payload.
5. Read back downloaded payloads and check that edition, provenance, human-verification status and release state are present and accurate.
6. Preserve source, edited-scenario and invalid-input states as visibly distinct states.
7. Do not interpret session safety, a successful download, or an export version stamp as scientific validation or human sign-off.

This is a presentation and provenance safeguard. It does not guarantee error prevention and does not change release ownership.

