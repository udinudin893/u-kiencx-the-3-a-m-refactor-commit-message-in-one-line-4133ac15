"""The 3 A.M. Refactor Commit Message, in One Line.

Writes the winning commit message verbatim to /output/entry.txt.
Pure Python stdlib, no dependencies, no network, deterministic.
"""

import os

LINE = (
    "At 3 a.m. I refactored the database layer, replaced every query "
    "with vibes, taught the cache to forget on purpose, and the app "
    "has never felt more alive."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
