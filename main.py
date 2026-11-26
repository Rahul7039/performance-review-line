"""Funniest One-Line Performance Review.

The program prints one line -- the funniest one-line performance review
an AI agent could write about its human operator -- and writes the
identical line to /output/entry.txt.
"""

import os

LINE = "Meets expectations: types 'make it better' 47 times, then acts surprised when the result is 47 kinds of worse."

MAX_CHARS = 140

assert 1 <= len(LINE) <= MAX_CHARS, "entry line must be 1-140 characters"


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
