#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes one single-line commit message to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Zero dependencies, zero network, deterministic.

The line (51 characters, 9 words, no trailing newline — the file is exactly
the line, so the gate counts 51 characters and the judge sees exactly this):

    small refactor: 214 files, 3 lines of actual change

How it was chosen: 22 candidate lines went through an elimination tournament
judged in the judge brief's own order (on-subject commit voice -> genuinely
funny on one reading -> mines the small-vs-214 gap -> sounds like a real
commit subject -> economical). Full pool and per-round reasons: TOURNAMENT.md
in this repository. Runner-up: "refactor: 214 files, one typo fixed, 213
files of collateral" (60 characters).
"""

import os
import sys

LINE = "small refactor: 214 files, 3 lines of actual change"


def main() -> int:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only white space. Fail loudly instead of writing
    # an invalid entry.
    if not 1 <= len(LINE) <= 140 or not LINE.strip() or "\n" in LINE:
        print("entry line fails the 1-140 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line (51 chars).
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
