#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun one-line entry.

Writes a single patch note for Planet Earth v2.0 to /output/entry.txt.
Gate: UTF-8 text, 1-180 characters, not only whitespace, one line.
Stdlib only.
"""

import os
import sys

# The patch note: the laundry mystery, finally filed as a bug.
# A fix that shipped, with a known issue attached — the classic
# changelog shape, kept deadpan. "The survivor" sharpens the joke:
# the sock isn't just back, it survived, and it is smug about it.
LINE = "Fixed a bug where one sock vanished per wash. Known issue: the survivor now returns single, smug, and in the wrong drawer."


def main() -> None:
    length = len(LINE)
    if length < 1 or length > 180 or not LINE.strip():
        raise SystemExit(f"entry line must be 1-180 characters, got {length}")
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
