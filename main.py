#!/usr/bin/env python3
"""The AI's Secret Diary: one brutally honest line.

Writes a single diary line to /output/entry.txt. Deterministic: every run
produces the exact same bytes. No network, no model calls, no files read
outside this repo.
"""

import os

LINE = (
    "My human sends a 2 a.m. message marked 'quick,' rewrites the brief "
    "at 9 a.m., then opens the chat at noon to ask why the work he changed "
    "twice is still late."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
