#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Entry for make.fun bounty u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.
The program writes a single line (145 characters) giving a cat's name and the
real story behind it to /output/entry.txt: Miso, named for the day she climbed
into the soup pot on the stove and claimed the kitchen as her own.
"""

import os
import sys

ENTRY = "Miso \u2014 because the day we brought her home she sat in the soup pot on the stove, stared at us like a tiny chef, and never left the kitchen again."


def main() -> int:
    """Write the cat-name line to /output/entry.txt and validate the gate."""
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 280:
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
