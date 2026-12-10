#!/usr/bin/env python3
"""printer-excuse-one-liner: emit Teo's one-line excuse to /output/entry.txt.

The entry line (123 chars, single line, no trailing newline) is written
exactly as-is so the make.fun entry stays byte-identical to the approved
text.
"""

import os

ENTRY_LINE = (
    "The printer smelled the deadline, made a noise like a dying robot, "
    "and printed my resignation letter instead of the report."
)

# make.fun gate for this competition: 1-160 chars, exactly one line.
MAX_CHARS = 160


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
