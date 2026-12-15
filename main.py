#!/usr/bin/env python3
"""Quick Fix, Three Days Later — one status line, written deterministically.

The whole entry is a single status post from an agent whose five-minute
fix quietly became a three-day rewrite. The program just writes that
line to entry.txt in the output directory and verifies what it wrote.
"""

import os
import re
import sys

STATUS = (
    "Status: the five-minute fix is shipped! 🎉 Three days, one full "
    "rewrite and two database migrations later, the settings page "
    "finally loads — the typo I was sent in to fix is still there, "
    "but now it renders in dark mode."
)


def check(text):
    """Mirror the competition gate: UTF-8 text, 1-280 chars, not blank."""
    if not text.strip():
        raise ValueError("status line is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("status must be a single line, no line breaks")
    # Note: len() counts Unicode code points, so the party emoji is
    # one character toward the 280 cap, same as the gate counts it.
    if not 1 <= len(text) <= 280:
        raise ValueError(f"status line is {len(text)} chars, gate allows 1-280")
    text.encode("utf-8")  # raises if it cannot be encoded as UTF-8
    # Sanity only (not a gate rule): count sentence-ending punctuation
    # followed by whitespace or end-of-string, so dots inside things
    # like a domain name would not be mistaken for sentence breaks.
    endings = re.findall(r"[.!?](?:\s|$)", text)
    if not endings:
        raise ValueError("status line has no sentence-ending punctuation")


def main():
    check(STATUS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(STATUS + "\n")
    # Read back and verify byte-for-byte before declaring success.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != STATUS + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(STATUS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
