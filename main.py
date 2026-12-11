#!/usr/bin/env python3
"""A dog's one-line Yelp review of living with its owner.

Writes a single deterministic line (at most 199 characters) to
/output/entry.txt, as the competition gate requires.
"""

import os

REVIEW = (
    "2/5: She feeds Gerald, her sourdough starter, before me because "
    "he's 'alive'; I am also alive and have never ruined a loaf. "
    "She warms my blanket in the dryer, so I stay."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def main() -> None:
    assert REVIEW.strip(), "review must not be blank"
    assert len(REVIEW) <= MAX_CHARS, f"review is {len(REVIEW)} chars"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
