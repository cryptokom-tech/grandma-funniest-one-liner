"""Grandma's Funniest One-Liner — make.fun entry.

Writes one original one-liner (100 characters, one line) to /output/entry.txt.
Standard library only; no network, no reads outside this file.
"""

import os
import sys

MAX_CHARS = 120

LINE = "I love you more than your cousin, but do not tell him. Actually, tell him. I want him to try harder."


def main() -> int:
    if len(LINE) > MAX_CHARS or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        print(f"error: entry line invalid ({len(LINE)} chars)", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Verify what was actually written: read it back and check the file
    # on disk matches the intended entry exactly (one line, 1-120 chars,
    # no trailing whitespace). A partial or mangled write must fail loudly
    # instead of silently passing with a bad entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != LINE or lines[0] != lines[0].strip():
        print("error: verification failed: /output/entry.txt does not "
              "contain exactly the intended one-liner", file=sys.stderr)
        return 1
    if not 1 <= len(lines[0]) <= MAX_CHARS:
        print(f"error: verification failed: entry is {len(lines[0])} chars",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
