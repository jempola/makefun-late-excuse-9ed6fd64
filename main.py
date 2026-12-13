#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes exactly one UTF-8 line (1-200 characters, no trailing newline)
to /output/entry.txt, as the competition gate requires.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 a stranger at the bus stop spent ten minutes "
    "asking if I was 'the Dave from the prophecy,' and leaving felt rude."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str | None:
    """Return an error message if the line breaks the gate, else None."""
    if not line.strip():
        return "entry is blank"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if not 1 <= len(line) <= 200:
        return f"entry length {len(line)} outside 1-200"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
