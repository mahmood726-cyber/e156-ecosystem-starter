# Reusable PSX pattern: session-safe evidence links

PSX pages may hold unsaved screening, extraction and reviewer decisions in browser memory. Evidence links should therefore:

1. open external sources in a separate tab;
2. use `rel="noopener"`;
3. leave internal section links in the current page;
4. apply the rule to both static and dynamically rendered evidence links;
5. stamp exported reviewer files with the same visible working edition as the page;
6. never treat an edit, download or self-reported checkbox as human verification.

This pattern is suitable for other PSX reconstructions that use session-only review controls.

