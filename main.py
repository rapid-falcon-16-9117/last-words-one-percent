#!/usr/bin/env python3
"""Last Words at One Percent.

Writes the last words of a phone battery at 1% -- one single line of
plain text -- to entry.txt in the output directory.
"""

import os

LINE = "Between us: the 1% warning was a lie. I've been at 1% since lunch \u2014 I just stayed to watch you panic."


def main() -> None:
    # Self-check: the gate requires 1-200 UTF-8 characters, one line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    print(f"entry: {len(LINE)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
