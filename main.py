"""A houseplant's performance review of its owner.

Prints the review line; with MAKEFUN_OUTPUT_DIR set, also stores
the line plus a trailing newline as entry.txt there.
"""

import os
import sys

ENTRY = "Exceeds expectations at remembering to water everyone except himself; recommend immediate promotion to a window with less responsibility."


def write_entry(directory, line):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main(argv=None):
    # argv is accepted so callers can pass it, but nothing reads it.
    sys.stdout.write(ENTRY + "\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        write_entry(out_dir, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
