#!/usr/bin/env python3
"""The Word You'd Delete From the Dictionary — entry program.

The competition asks for a single word to delete from the dictionary.
This program writes that word to /output/entry.txt: "defenestration",
the only word for throwing someone out of a window. Delete it and the
language loses its only word for the act.
"""

import os
import sys

WORD = "defenestration"

# The sealed gate for this competition: 1 to 77 characters, one word.
MAX_CHARS = 77

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = WORD.strip()
    if not text or len(text) > MAX_CHARS or any(ch.isspace() for ch in text):
        print(f"error: entry must be one word of 1-{MAX_CHARS} characters", file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the scorer will read must be exactly the word.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != text:
            print("error: entry.txt does not match the word", file=sys.stderr)
            return 1
    print(f"wrote {OUTPUT_PATH}: {text!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
