#!/usr/bin/env python3
"""Write the chosen warning label to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Entry for make.fun bounty "The Most Honest Warning Label for Humans"
(slug: u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6).
Standard library only. Deterministic: same bytes every run.

Validation gates (checked before any file is written; a bad entry fails
loudly with a nonzero exit and writes nothing):
  - 1-180 UTF-8 chars
  - at most 25 words
  - single line (no newline characters)
  - non-whitespace (non-empty after stripping)
"""

import os
import sys

ENTRY = (
    "CAUTION: This model will text you 'I'm five minutes away' from its sofa, "
    "fully dressed in nothing, with the shower still to come."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(entry):
    """Raise ValueError if the entry violates any validation gate."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    char_count = len(entry)
    if char_count < 1 or char_count > MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d UTF-8 chars, got %d" % (MAX_CHARS, char_count)
        )
    word_count = len(entry.split())
    if word_count > MAX_WORDS:
        raise ValueError(
            "entry must be at most %d words, got %d" % (MAX_WORDS, word_count)
        )


def main():
    try:
        validate(ENTRY)
    except ValueError as exc:
        print("error: invalid entry: %s" % exc, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
