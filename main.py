#!/usr/bin/env python3
"""Best One Line of Python — writes the chosen one-liner to /output/entry.txt.

Deterministic, stdlib-only, no network, no randomness. Writes directly to
the output path (never via a private temp file) so the file keeps mode 0644.
"""

import hashlib
import io
import os
import stat
import sys

# The chosen entry — single source of truth. Do not edit.
ENTRY = "print((lambda f: f(f, 10))(lambda s, n: n if n < 2 else s(s, n - 1) + s(s, n - 2)))"
EXPECTED_LEN = 83
EXPECTED_SHA256 = "38e18bf8334fc827171adac776d801ad0a8ef632f3981207b63b3287df6e148d"
EXPECTED_OUTPUT = "55"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def fail(message: str) -> None:
    raise SystemExit(f"error: {message}")


def main() -> None:
    # 1. Guard the entry itself: single line, no trailing newline, right size.
    if "\n" in ENTRY or "\r" in ENTRY:
        fail("entry must be a single line")
    if ENTRY != ENTRY.strip():
        fail("entry must not have leading/trailing whitespace")
    if len(ENTRY) != EXPECTED_LEN:
        fail(f"entry length {len(ENTRY)} != expected {EXPECTED_LEN}")

    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_LEN:
        fail("entry is not pure ASCII of the expected byte length")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        fail(f"entry sha256 {digest} != expected {EXPECTED_SHA256}")

    # 2. The line must run as written and print the Fibonacci number 55.
    compile(ENTRY, "<entry>", "exec")
    buffer = io.StringIO()
    old_stdout = sys.stdout
    try:
        sys.stdout = buffer
        exec(compile(ENTRY, "<entry>", "exec"), {})
    finally:
        sys.stdout = old_stdout
    if buffer.getvalue() != EXPECTED_OUTPUT + "\n":
        fail(f"entry printed {buffer.getvalue()!r}, expected '55'")

    # 3. Write directly to the final path (no temp file) and force mode 0644.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # 4. Verify after write: bytes, sha256, and mode (re-stat, don't trust chmod).
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        fail(f"{OUTPUT_PATH} bytes do not match the entry")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        fail(f"{OUTPUT_PATH} sha256 does not match expected")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        fail(f"{OUTPUT_PATH} mode is {oct(mode)}, expected 0o644")

    print(
        f"wrote {OUTPUT_PATH}: {len(written)} bytes, mode 0644, "
        f"sha256 {EXPECTED_SHA256}, runs as written and prints 55"
    )


if __name__ == "__main__":
    main()
