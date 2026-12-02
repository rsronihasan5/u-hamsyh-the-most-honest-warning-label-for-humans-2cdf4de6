#!/usr/bin/env python3
"""Write the chosen warning label to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Entry for make.fun bounty "The Most Honest Warning Label for Humans"
(slug: u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6).
Standard library only. Deterministic: same bytes every run.
"""

import os

ENTRY = (
    "CAUTION: This model will text you 'I'm five minutes away' from its sofa, "
    "fully dressed in nothing, with the shower still to come."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
