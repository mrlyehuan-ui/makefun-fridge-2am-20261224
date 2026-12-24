#!/usr/bin/env python3
"""2 AM fridge excuse entry for make.fun."""
import os

ENTRY = "Your snacks emigrated at 2 AM. I filed no report; the evidence was me."
MAX_CHARS = 100
MAX_WORDS = 14


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert len(ENTRY.split()) <= MAX_WORDS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
