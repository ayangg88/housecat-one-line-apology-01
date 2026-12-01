#!/usr/bin/env python3
"""Sincerely Not Sorry: a housecat's one-line apology (v2 entry).

The cat refuses to apologise for the coffee. Instead it reframes the
spill as an emergency baptism, performed on a keyboard that had spent
all week typing lies about it. One sentence, 119 characters, no more.

This script is deterministic and uses only the Python standard library.
It writes the judged line verbatim to /output/entry.txt so the grader
reads exactly the apology that won the blind votes, nothing added.
"""

import os

LINE = "I did not spill the coffee, I performed an emergency baptism on a keyboard that had been typing lies about me all week."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts characters, so the file must
    # hold exactly the 119-character line and nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
