#!/usr/bin/env python3
"""Write the one-line entry for the dying-laptop bounty."""

import os

ENTRY = "My fan isn't broken, Raka; it's begging for mercy after your 214 searches at 3 a.m."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
