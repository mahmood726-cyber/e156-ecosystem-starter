#!/usr/bin/env python3
"""Verify bytes from an actual browser-saved PSX inputs.csv download.

This checks transport integrity only. It is not scientific validation, human
sign-off, submission or release approval.
"""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

EXPECTED_BYTES = 4108
EXPECTED_SHA256 = "55635e17bb52ba5ac99082267ac36d0206a7ffc0f7c048be5003fea1a2a9243d"

parser = ArgumentParser()
parser.add_argument("downloaded_file", type=Path)
args = parser.parse_args()

payload = args.downloaded_file.read_bytes()
digest = sha256(payload).hexdigest()

print("downloaded_file=<browser-returned path redacted>")
print(f"bytes={len(payload)}")
print(f"sha256={digest}")
print(f"expected_bytes={EXPECTED_BYTES}")
print(f"expected_sha256={EXPECTED_SHA256}")

if len(payload) != EXPECTED_BYTES or digest != EXPECTED_SHA256:
    raise SystemExit("FAIL: saved browser file differs from the displayed receipt")

print("PASS: actual saved browser file matches the displayed receipt")
