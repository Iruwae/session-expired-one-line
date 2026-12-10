#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one funny/painful rewrite of the classic
"your session has expired, please log in again" notice
to /output/entry.txt.
"""

import os

LINE = (
    "Your session has expired \u2014 please log in again. "
    "Your unsaved work has already moved on; it kept the dog, "
    "the house, and your last three hours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
