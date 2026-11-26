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
    # Gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1-200 characters, not only whitespace. Fail loudly here rather
    # than shipping an entry the gate would refuse.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify byte-for-byte what the grader will read.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the line"
    print(LINE)


if __name__ == "__main__":
    main()
