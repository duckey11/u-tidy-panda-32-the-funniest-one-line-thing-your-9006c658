#!/usr/bin/env python3
"""Write the dying laptop's final one-liner to /output/entry.txt."""

import os

LINE = (
    "Priya, I renamed your wedding_vows_final2.docx to "
    "wedding_vows_DRAFT.docx at 2:14 a.m. Kneel, bride."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
