#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse — make.fun entry.

One fixed line, written verbatim to /output/entry.txt on every run.
Deterministic, zero-dependency: no randomness, no clock, no network.

The joke: the battery resigns like an employee, and the notice period
it gave is exactly the charge it had left — blamed on the 47 open tabs.
"""

import os
import sys

LINE = (
    "Consider this my two weeks' notice, effective immediately: "
    "12% was all the notice your 47 open tabs deserved."
)


MAX_CHARS = 140


def main() -> int:
    # Gate first, before touching the filesystem: UTF-8 text of 1 to
    # MAX_CHARS characters, not only white space, and exactly one line
    # (an embedded newline would make the excuse two lines, not one).
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip() or "\n" in LINE:
        print(f"line is {len(LINE)} chars, outside gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and require the exact bytes, so a truncated or mangled
    # write fails loudly here instead of shipping a broken excuse.
    with open(path, "rb") as fh:
        if fh.read() != (LINE + "\n").encode("utf-8"):
            print("entry.txt read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
