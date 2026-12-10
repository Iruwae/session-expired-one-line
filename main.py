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


MAX_LINE_LENGTH = 199


def validate_line(line: str) -> None:
    """Refuse to write a line that is blank, multi-line, or too long."""
    if not line.strip():
        raise SystemExit("error: line is blank, refusing to write")
    if "\n" in line or "\r" in line:
        raise SystemExit("error: line contains a newline, refusing to write")
    if len(line) > MAX_LINE_LENGTH:
        raise SystemExit(
            f"error: line is {len(line)} characters, "
            f"over the {MAX_LINE_LENGTH} limit, refusing to write"
        )


def main() -> None:
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
