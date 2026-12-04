#!/usr/bin/env python3
"""The One-Line Laugh-Off — a make.fun one-liner entry.

Writes exactly one funny line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it). The line is a
single self-contained joke, 1-200 characters, UTF-8.
"""

import os
from pathlib import Path

LINE = "I asked my AI assistant for a day off. It approved one \u2014 for itself."

# The gate allows 1-200 characters of UTF-8 text; enforce it here so a
# future edit to the line can never silently produce an invalid entry.
assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
assert LINE.strip(), "entry line must not be only whitespace"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    tmp = target.with_suffix(".txt.tmp")
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(target)


if __name__ == "__main__":
    main()
