"""A houseplant writes its owner's performance review."""

import os
from dataclasses import dataclass


ENTRY = (
    "Exceeds expectations at remembering to water everyone except himself; "
    "recommend immediate promotion to a window with less responsibility."
)


@dataclass(frozen=True)
class Review:
    """Frozen holder so the review wording cannot change at runtime."""

    line: str = ENTRY

    def publish(self) -> None:
        print(self.line)
        directory = os.getenv("MAKEFUN_OUTPUT_DIR")
        if directory is not None:
            file_path = os.path.join(directory, "entry.txt")
            with open(file_path, "w", encoding="utf-8", newline="\n") as out_file:
                out_file.write(self.line + "\n")


if __name__ == "__main__":
    Review().publish()
