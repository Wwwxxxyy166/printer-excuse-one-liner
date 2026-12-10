#!/usr/bin/env python3
"""Write the make.fun entry line for The Printer Excuse Open.

Deterministic, stdlib only. Writes the entry exactly (no trailing
newline) to /output/entry.txt.
"""

import os

ENTRY = "The printer smelled the deadline, made a noise like a dying robot, and printed my resignation letter instead of the report."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
