#!/usr/bin/env python3
"""Write one brutally honest changelog line to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is 152 characters, inside the
contest's 1-160 gate. It reads as a real release note for an everyday
habit, names a concrete time and a concrete failure with flat factual
language, and the last clause quietly admits the fix was the bug all
along.
"""

import os

# v2.4.1 of a human: the 3 a.m. wake-up, fixed so precisely that the
# fix became the bug.
ENTRY = (
    "v2.4.1 \u2014 Fixed the 3 a.m. wake-up: it now arrives at 3 a.m. "
    "sharp, with no alarm, no reason, and no way back to sleep. "
    "Known issue: the fix was the bug."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 160


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
