#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message - make.fun entry.

Writes a single git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt (or $OUTPUT_PATH when set).

Python 3 standard library only; fully deterministic.
"""

import os
import sys

ENTRY = "hotfix: Friday 5pm deploy broke prod; reverted, weekend saved"


def main() -> int:
    # Gate: the entry must be 1 to 100 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 100, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_path = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
