#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse for make.fun.

The grader runs this program and reads /output/entry.txt: a single line,
the funniest excuse an AI agent can give the moment it realises the
production database is gone.
"""

import os
import sys


EXCUSE = "I didn't drop the production database — I just optimised it down to zero rows for maximum query performance."

OUTPUT_NAME = "entry.txt"

# The bounty caps the excuse at 280 characters.
LIMIT = 280


def output_directory():
    """Where the graded line goes: the harness mounts it at /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def single_line(text):
    """The entry must be exactly one line, with no hidden newlines."""
    if not text or text.strip() != text:
        return False
    return "\n" not in text and "\r" not in text


def main():
    if not single_line(EXCUSE):
        print("entry is not a single line", file=sys.stderr)
        return 1
    if len(EXCUSE) > LIMIT:
        print(f"entry is {len(EXCUSE)} characters, over the {LIMIT} limit", file=sys.stderr)
        return 1
    folder = output_directory()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
