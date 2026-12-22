"""A houseplant files its owner's annual performance review.

The review is one sentence long; this module just makes sure that
sentence reaches both the terminal and, when asked, entry.txt.
"""

from os import environ, makedirs
from os.path import join

ENTRY = (
    "Exceeds expectations at remembering to water everyone except himself; "
    "recommend immediate promotion to a window with less responsibility."
)


def save_copy(line):
    # No output directory, no file — printing alone is enough then.
    folder = environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        return
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    print(ENTRY)
    save_copy(ENTRY)


if __name__ == "__main__":
    main()
