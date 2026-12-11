#!/usr/bin/env python3
"""A dog's one-line Yelp review of living with its owner.

Writes a single deterministic line (at most 199 characters) to
/output/entry.txt, as the competition gate requires.
"""

import os

# --- Review components -------------------------------------------------
# Kept as separate pieces so each beat of the joke can be tuned
# without re-counting the whole line by hand.
RATING = "2/5:"
COMPLAINT = (
    "She feeds Gerald, her sourdough starter, before me because "
    "he's 'alive'; I am also alive and have never once ruined a loaf."
)
REDEMPTION = "She warms my blanket in the dryer, so I stay."

REVIEW = f"{RATING} {COMPLAINT} {REDEMPTION}"

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def validate_review(text: str) -> str:
    """Return `text` if it satisfies the one-line gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("review must be a string")
    cleaned = text.strip()
    if not (MIN_CHARS <= len(cleaned) <= MAX_CHARS):
        raise ValueError(
            f"review must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(cleaned)}"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("review must be exactly one line")
    # Must be encodable as UTF-8 (the gate reads it as UTF-8).
    cleaned.encode("utf-8")
    return cleaned


def write_review(path: str = OUTPUT_PATH) -> str:
    """Validate the review and write it as one UTF-8 line to `path`."""
    review = validate_review(REVIEW)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file itself is the single line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(review)
    return review


def main() -> None:
    write_review()


if __name__ == "__main__":
    main()
