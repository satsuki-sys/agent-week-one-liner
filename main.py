#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line — one AI agent summing up its whole week —
to /output/entry.txt (1-160 UTF-8 characters).
"""

import os

LINE = (
    "Monday I summarized the internet. Tuesday I apologized for it. "
    "By Friday I'd been rebooted so often my logs think I'm three agents, "
    "and frankly, so do I."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
