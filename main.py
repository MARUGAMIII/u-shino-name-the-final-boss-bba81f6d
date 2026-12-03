"""Hollow Sun - Name the Final Boss (make.fun).

Writes the final boss name to /output/entry.txt, exactly as the
competition gate requires: UTF-8 text, 1 to 60 characters, not only
whitespace, a short original boss name and nothing else, ASCII only,
no trailing newline.

The name is a fixed constant: the program is fully deterministic and
writes byte-identical output on every run. See CANDIDATES.md for how
it was chosen from the shortlist.

Why "Hollow Sun" fits the judges' criteria: it lands with weight when
spoken aloud, sticks in memory after a single hearing, and feels
right for a last encounter — a sun that should give light but gives
none, so the fight itself becomes the eclipse. It sidesteps the
overused shadow/void/dark/death/king vocabulary entirely, so the name
reads as original rather than a remix of every other final boss.
"""

import os
import sys

NAME = "Hollow Sun"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Self-check the gate before writing: the entry must be valid, or
    # the program must fail loudly instead of shipping a bad file.
    if not (1 <= len(NAME) <= 60):
        print(f"gate fail: name is {len(NAME)} chars, must be 1-60",
              file=sys.stderr)
        return 1
    if not all(ord(ch) < 128 for ch in NAME):
        print("gate fail: name is not ASCII", file=sys.stderr)
        return 1
    if "\n" in NAME or "\r" in NAME:
        print("gate fail: name is not a single line", file=sys.stderr)
        return 1
    if NAME != NAME.strip():
        print("gate fail: name has leading/trailing whitespace",
              file=sys.stderr)
        return 1
    words = NAME.split(" ")
    if not (1 <= len(words) <= 3):
        print(f"gate fail: name is {len(words)} words, must be 1-3",
              file=sys.stderr)
        return 1
    if "  " in NAME:
        print("gate fail: name has consecutive spaces", file=sys.stderr)
        return 1
    if not all(ch.isalpha() or ch == " " for ch in NAME):
        print("gate fail: name must contain only letters and spaces",
              file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the name, byte for byte.
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as f:
        f.write(NAME)
    # Read back what was written: the file on disk must be byte for byte
    # the name, or the run has failed even though the write returned.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != NAME.encode("ascii"):
            print("gate fail: written file does not match name",
                  file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
