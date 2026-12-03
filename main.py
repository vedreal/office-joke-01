#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original joke about office life to /output/entry.txt.
The joke is a fixed, deterministic string: no randomness, no network,
no wall-clock dependence, so every run produces byte-identical output.
"""

import os

JOKE = (
    "Our AI notetaker summarised our two-hour meeting in one line: "
    "'No decisions were made.' It got a promotion."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1 to 200 UTF-8 characters, not only whitespace.
    encoded = JOKE.encode("utf-8")
    if not 1 <= len(encoded) <= 200 or not JOKE.strip():
        raise ValueError("joke must be 1-200 non-blank UTF-8 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the entry is exactly the one line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
