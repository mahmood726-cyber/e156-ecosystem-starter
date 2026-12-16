# Tested PSX export-receipt pattern

Status: **live-tested with JSON and CSV downloaded-file readback**

For every reviewer-facing export:

1. encode the exact payload as UTF-8;
2. assign a content-appropriate MIME type;
3. calculate byte count and SHA-256 from those exact bytes;
4. trigger the local download;
5. announce filename, byte count and digest in a polite accessible live region;
6. state that the receipt is not scientific validation, human sign-off or submission; and
7. independently read back at least one downloaded payload and match its byte count and digest.

A click, focus state or displayed receipt alone is not byte-level verification. Reuse this interaction pattern without copying project-specific scientific data or changing evidence and release gates.

Verified reference implementation: https://mahmood726-cyber.github.io/reconstructions/vericiguat/
