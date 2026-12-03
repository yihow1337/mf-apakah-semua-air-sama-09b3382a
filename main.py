#!/usr/bin/env python3
"""Write the one-line answer to "Apakah semua air sama?" to the output dir."""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

# Fallback copy of entry.txt, kept byte-identical to it, in case only this
# file is run. Edit entry.txt and this constant together.
FALLBACK = "Tidak — zatnya satu, namanya tiga: di gelas rezeki, di sawah berkah, di laptop Rp4,5 juta."


def read_line():
    """The entry is the first line of entry.txt, trailing whitespace removed."""
    try:
        with open(SOURCE, encoding="utf-8") as fh:
            line = fh.read().splitlines()[0].rstrip()
    except (OSError, IndexError):
        line = FALLBACK
    if not line.strip() or len(line) > 140:
        sys.exit("entry text fails the gate: 1-140 non-blank characters required")
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(read_line() + "\n")
    print(path)


if __name__ == "__main__":
    main()
