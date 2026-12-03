#!/usr/bin/env python3
"""Verify /output/entry.txt for u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.

Checks (per the sealed gate in RULES.txt):
- file exists at /output/entry.txt (or $ENTRY_OUT override)
- decodes as UTF-8
- 1-280 characters, not only whitespace
- exactly one word, letters only
"""
import os
import re
import sys

PATH = os.environ.get("ENTRY_OUT", "/output/entry.txt")


def main() -> int:
    if not os.path.exists(PATH):
        print(f"FAIL: {PATH} does not exist")
        return 1
    raw = open(PATH, "rb").read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        print(f"FAIL: not valid UTF-8: {e}")
        return 1
    if not (1 <= len(text) <= 280):
        print(f"FAIL: length {len(text)} chars, must be 1-280")
        return 1
    if not text.strip():
        print("FAIL: only whitespace")
        return 1
    stripped = text.strip()
    if len(stripped.split()) != 1:
        print(f"FAIL: not exactly one word: {stripped!r}")
        return 1
    word = stripped
    if not re.fullmatch(r"[A-Za-z]+", word):
        print(f"FAIL: word contains non-letters: {word!r}")
        return 1
    print(f"PASS: {word!r} ({len(word)} chars, 1 word, letters only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
