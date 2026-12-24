#!/usr/bin/env python3
"""
make.fun entry: The 2 AM Fridge Excuse
Slug: u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69
Gate: /output/entry.txt — UTF-8 text, 1..100 characters, at most 15 words.
Pure stdlib only; no network access, no third-party packages.
"""
import os
import re
import sys

ENTRY = "Your snacks emigrated at 2 AM. I filed no report — the evidence was me."
MAX_CHARS = 100
MAX_WORDS = 15


def _words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9'][A-Za-z0-9']*", text))


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    chars = len(ENTRY)
    words = _words(ENTRY)
    char_ok = 1 <= chars <= MAX_CHARS
    word_ok = MAX_WORDS is None or words <= MAX_WORDS

    print(ENTRY)
    tail = f"/{MAX_WORDS}" if MAX_WORDS is not None else ""
    print(f"[self-test] chars={chars}/{MAX_CHARS} words={words}{tail}", file=sys.stderr)
    if not (char_ok and word_ok):
        print("[self-test] FAIL: entry exceeds the gate limit", file=sys.stderr)
        return 1
    print("[self-test] PASS: entry within gate", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
