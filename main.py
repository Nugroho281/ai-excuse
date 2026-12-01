#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline. Pure Python stdlib only.
"""

import os

LINE = "I was on time. The deadline showed up late, so I logged it as overdue."


def validate_entry(line: str) -> None:
    """Gate mirror: exactly one line, 1-240 chars, not only whitespace."""
    if not line or line.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line.rstrip("\n") or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 240:
        raise ValueError("entry must be 1-240 characters")


def main() -> None:
    validate_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
