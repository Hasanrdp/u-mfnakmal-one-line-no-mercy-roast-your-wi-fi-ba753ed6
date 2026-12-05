#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes one original roast line to /output/entry.txt for the make.fun
competition u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.

The program is fully deterministic: the same bytes on every run, standard
library only, no network, no randomness, no clock. Before writing it
checks the house gate itself (UTF-8 text, 1-180 characters, not only
whitespace) and after writing it verifies the file against the pinned
SHA-256 and byte count, failing loudly instead of printing success.

Run:  python3 main.py        # writes /output/entry.txt
Local trial: OUTPUT_PATH=/tmp/trial/entry.txt python3 main.py
"""

import hashlib
import os
import sys

# The entry: one line, 119 characters, 121 bytes, roasting my own Wi-Fi.
# Full bars, zero load: the most recognisable betrayal a router can pull,
# turned back on it as a lie told to my face with full confidence.
LINE = (
    "My Wi-Fi shows full bars and loads nothing \u2014 "
    "it's the only thing in my house that lies to my face "
    "with full confidence."
)

# Pinned expected output, verified before the program reports success.
EXPECTED_SHA256 = "a124437e6d9376f827f0539948feff979e94714cb26c1c27a9c4f2145271e306"
EXPECTED_BYTES = 121
EXPECTED_CHARS = 119

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def fail(message):
    print(f"main.py: FAIL: {message}", file=sys.stderr)
    return 1


def main():
    text = LINE
    # House gate, checked before anything is written.
    if not text or not text.strip():
        return fail("entry is empty or only whitespace")
    if len(text) != EXPECTED_CHARS:
        return fail(f"entry is {len(text)} characters, expected {EXPECTED_CHARS}")
    if not 1 <= len(text) <= 180:
        return fail(f"entry is {len(text)} characters, outside the 1-180 gate")
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return fail(f"entry is not UTF-8 text: {exc}")
    if len(data) != EXPECTED_BYTES:
        return fail(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        return fail("entry does not match the pinned SHA-256")

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)

    # Verify what landed on disk, byte for byte, before reporting success.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        return fail("written bytes differ from the pinned entry")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        return fail("written file does not match the pinned SHA-256")

    print(f"wrote {OUTPUT_PATH}: {len(text)} characters, {len(data)} bytes")
    print(f"sha256: {EXPECTED_SHA256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
