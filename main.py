"""One Line: The Funniest Excuse for Calling in Sick.

Prints the excuse and writes the exact same line, with no trailing
newline, to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, no network, no files read: the line is a
constant in this file. The 1-160 character gate is asserted on
every run so an over-long edit can never slip through silently.
"""

import os
import sys

# The turn: the immune system stops being a body part and becomes
# a workforce. It unionizes, walks out at a specific hour, and its
# list of demands escalates from weekends to hazard pay to the
# boss himself as the first concession. The caller is not lazy or
# vague; he is management reporting a strike he cannot settle.
LINE = (
    "Can't come in today, boss: my immune system has unionized, "
    "walked out at 6 a.m., and is demanding weekends, hazard pay, "
    "and you as the first concession."
)

MAX_CHARS = 160  # kit gate: UTF-8 text of 1 to 160 characters


def main() -> int:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
