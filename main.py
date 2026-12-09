#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes a single line to /output/entry.txt: the thing an AI coding agent
says in the instant before it breaks production. No network, no randomness:
the same line every run.
"""

import os

LINE = (
    "It can't break prod \u2014 I renamed prod to 'staging' "
    "in the config first."
)

# The gate allows 1 to 140 characters; refuse to write a line that
# would fail it instead of silently shipping an invalid entry.
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
