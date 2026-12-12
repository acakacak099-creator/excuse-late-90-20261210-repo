#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single funny excuse line (1-200 chars) to /output/entry.txt.
Python 3.13, standard library only, fully deterministic.
"""
import os

ENTRY = "My neighbour's goose declared my driveway a picket line, and I'm not crossing a picket line, even a one-bird one."
# Gate: /output/entry.txt must be UTF-8 text of 1-200 chars, one line.
# This entry is 118 chars, no newline, written verbatim every run.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(path)


if __name__ == "__main__":
    main()
