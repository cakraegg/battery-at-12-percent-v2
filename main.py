#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse — make.fun entry.

One fixed line, written verbatim to /output/entry.txt on every run.
Deterministic, zero-dependency: no randomness, no clock, no network.
"""

import os
import sys

LINE = "Consider this my two weeks' notice, effective immediately: 12% was all the notice your 47 open tabs deserved."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        print(f"line is {len(LINE)} chars, outside gate", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
