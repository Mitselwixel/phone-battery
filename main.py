#!/usr/bin/env python3
"""phone-battery — one deadpan line from a phone battery at 3%.

The battery acts as a flat, unimpressed witness: it itemizes where
the charge actually went and lets the contrast deliver the verdict,
without explaining the joke.

Output contract (media text program/v1):
  * Writes a single UTF-8 line to ``entry.txt``.
  * Directory: ``MAKEFUN_OUTPUT_DIR`` when that environment variable
    is set to a non-empty value, otherwise the fixed ``/output``.
  * The directory is created if needed; the file itself is left
    world-readable (mode 0o644) for the checker to pick up.

Stdlib only and fully deterministic: every run writes the same line.
"""

import os

# The line is assembled from its two beats so each half can be read
# (and sanity-checked) on its own: the accounting, then the verdict.
# Joining them with a single space reproduces the final entry exactly.
_ACCOUNTING = (
    "Down to 3%: 94% spent on strangers organizing fridges, "
    "3% ignoring Mom's 'call me.'"
)
_VERDICT = "Excellent priorities."

LINE = f"{_ACCOUNTING} {_VERDICT}"


def resolve_output_dir() -> str:
    """Return where entry.txt belongs.

    A non-empty MAKEFUN_OUTPUT_DIR wins (local checks, harness runs);
    an unset or empty value falls back to the platform's /output.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured if configured else "/output"


def write_entry(output_dir: str) -> str:
    """Write LINE (plus trailing newline) to <output_dir>/entry.txt.

    Creates the directory when missing and pins the file mode to
    0o644 regardless of the process umask. Returns the file path.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
