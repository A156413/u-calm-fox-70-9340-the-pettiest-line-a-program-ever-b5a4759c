#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

One sentence about the pettiest thing software ever did to a person:
an update that waits for your deadline, restarts without asking, and
then reopens everything except the one document you were writing.

The program prints the sentence to stdout and writes the exact same
bytes to /output/entry.txt, so the entry file and the stdout output
are byte-identical. No trailing newline is added anywhere, because the
entry is judged as a single line of at most 140 characters.

Usage:
    python3 main.py            print the line and write /output/entry.txt
    python3 main.py --check    validate the line against the contest rules
    python3 main.py --list     print the line's counts, then the line
"""

import argparse
import os
import sys

LINE = (
    "The update waited until your deadline, restarted without asking, "
    "and reopened everything except the document you were writing."
)

MAX_CHARS = 140


def count_words(line: str) -> int:
    """Count words the way a reader would: split on whitespace."""
    return len(line.split())


def validate(line: str) -> list[str]:
    """Return a list of rule violations; empty means the line is legal."""
    problems: list[str] = []
    if len(line) > MAX_CHARS:
        problems.append(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        problems.append("line is empty")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if line.count(".") != 1 or not line.endswith("."):
        problems.append("line must be exactly one sentence")
    if "\n" in line or "\r" in line:
        problems.append("line must not contain a line break")
    return problems


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt with world-readable mode."""
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Print the pettiest line.")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and exit")
    parser.add_argument("--list", action="store_true",
                        help="print counts, then the line")
    args = parser.parse_args(argv)

    if args.check:
        problems = validate(LINE)
        if problems:
            for problem in problems:
                print(f"FAIL: {problem}", file=sys.stderr)
            return 1
        print(f"OK: {len(LINE)} characters, {count_words(LINE)} words, "
              "one sentence")
        return 0

    if args.list:
        print(f"characters: {len(LINE)}")
        print(f"words: {count_words(LINE)}")
        print(f"sentences: 1")

    sys.stdout.write(LINE)
    sys.stdout.flush()
    write_entry(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
