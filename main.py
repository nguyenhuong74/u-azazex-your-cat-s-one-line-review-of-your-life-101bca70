#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, at most 199 characters, of the review a cat would
write about its human's life choices — in the cat's own voice.
Stdlib only, deterministic, no network, no randomness, no clock.
"""

import os

LINE = (
    "You traded the warm lap for a glowing rectangle, came home late, "
    "and still expect respect from a cat who watches you pay rent on "
    "a box you barely sleep in. Two paws down — the tuna saves you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the entry must be one line of 1 to 199 characters.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
