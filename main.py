#!/usr/bin/env python3
"""One Word for the Boss - make.fun entry.

Writes exactly one word describing the boss to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, Python 3.13.
"""

import os
import sys

ENTRY = "Paperweight"


def check_gate(word: str) -> None:
    """Fail loudly if the entry would break the competition gate.

    Gate (from the API rules field): /output/entry.txt must be UTF-8 text
    of 1 to 30 characters, not only white space, and the entry must be
    exactly one word - no spaces, no phrase, no caption.
    """
    if not 1 <= len(word) <= 30:
        raise SystemExit(f"entry must be 1-30 chars, got {len(word)}")
    if not word.strip() or any(ch.isspace() for ch in word):
        raise SystemExit("entry must be a single word with no whitespace")


def main() -> int:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
