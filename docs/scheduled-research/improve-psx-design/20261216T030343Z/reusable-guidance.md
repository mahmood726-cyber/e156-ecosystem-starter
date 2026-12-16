# Reusable PSX export-receipt pattern

Status: source-tested and live-tested with downloaded-byte comparison for two representative JSON exports.

For every reviewer-facing export:

1. encode the exact payload as UTF-8;
2. calculate the byte count and SHA-256 from those bytes;
3. assign a content-appropriate MIME type;
4. trigger the local download;
5. update a polite live region with filename, byte count and digest; and
6. state that the receipt proves byte identity only—not scientific validity, human sign-off or submission.

Keep the export controls usable on narrow layouts with wrapping and full-size targets. Verify the downloaded bytes separately when the environment permits; observing a click or live receipt alone is not final byte-level confirmation.

Do not copy payload contents or evidence states between projects. Reuse only the interaction and receipt pattern.
