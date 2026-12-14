#!/usr/bin/env python3
"""phone-battery — one deadpan line from a phone battery at 3%.

Writes the entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output). Stdlib only,
deterministic: the same line every run.
"""

import os

LINE = (
    "Down to 3%: 94% spent on strangers organizing fridges, "
    "3% ignoring Mom's 'call me.' Excellent priorities."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
