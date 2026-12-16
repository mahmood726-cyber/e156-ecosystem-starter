#!/usr/bin/env python3
"""Verify the canonical PSX vericiguat inputs.csv fixture.

This checks the exact UTF-8 bytes independently of the reconstruction page.
It does not read back a browser download and does not constitute human
scientific sign-off.
"""

from hashlib import sha256
from pathlib import Path

EXPECTED_BYTES = 4108
EXPECTED_SHA256 = "55635e17bb52ba5ac99082267ac36d0206a7ffc0f7c048be5003fea1a2a9243d"

path = Path(__file__).with_name("inputs.csv")
payload = path.read_bytes()
digest = sha256(payload).hexdigest()

print(f"file={path.name}")
print(f"bytes={len(payload)}")
print(f"sha256={digest}")
print(f"expected_bytes={EXPECTED_BYTES}")
print(f"expected_sha256={EXPECTED_SHA256}")

if len(payload) != EXPECTED_BYTES or digest != EXPECTED_SHA256:
    raise SystemExit("FAIL: fixture differs from the canonical page receipt")

print("PASS: fixture matches the canonical page receipt")
