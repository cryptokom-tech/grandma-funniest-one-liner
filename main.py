"""Grandma's Funniest One-Liner — make.fun entry.

Validates the entry line, writes it to /output/entry.txt, then
reads the file back to prove the write landed byte-for-byte.
"""

import os
import sys

ENTRY = "I love you more than your cousin, but do not tell him. Actually, tell him. I want him to try harder."
TARGET = "/output/entry.txt"


# Gate for the entry line: it must be valid UTF-8, a single line,
# and between 1 and 120 characters long. Anything else is rejected
# before anything is written.
def validate(line):
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= 120:
        return False
    if "\n" in line or "\r" in line:
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def write_entry(line):
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def verify(line):
    with open(TARGET, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != line + "\n":
        return False
    if saved.rstrip("\n") != saved.rstrip():
        return False
    if saved.rstrip("\n").endswith((" ", "\t")):
        return False
    return saved.count("\n") == 1


def main():
    if not validate(ENTRY):
        print("entry failed validation", file=sys.stderr)
        return 1
    write_entry(ENTRY)
    if not verify(ENTRY):
        print("written entry did not verify", file=sys.stderr)
        return 1
    print("entry written to " + TARGET)
    return 0


if __name__ == "__main__":
    sys.exit(main())
