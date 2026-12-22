"""One-line entry for the make.fun bounty: Your Houseplant Writes Your Performance Review."""

import os
from pathlib import Path

ENTRY = (
    "Exceeds expectations at remembering to water everyone except himself; "
    "recommend immediate promotion to a window with less responsibility."
)


def save_copy(output_dir: str) -> None:
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    # Print the entry, and also save it when an output directory is provided.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        save_copy(output_dir)


if __name__ == "__main__":
    main()
