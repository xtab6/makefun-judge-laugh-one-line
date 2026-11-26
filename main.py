#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — entry program.

Writes exactly one funny line (<= 200 characters) to /output/entry.txt
and prints it to stdout. Deterministic: the same bytes on every run.
No network, no randomness, no input.

The line:
    My printer has never jammed on a document nobody needed.
    It can smell fear, and it feeds on deadlines.
"""

import os

LINE = "My printer has never jammed on a document nobody needed. It can smell fear, and it feeds on deadlines."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
