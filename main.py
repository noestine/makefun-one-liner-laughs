"""One-Liner Laughs entry for make.fun (u-coral-404-one-liner-laughs-aa872d41).

Writes exactly one funny line to /output/entry.txt:
a single line, 1-200 characters, UTF-8, not only whitespace.

Stdlib only, offline, deterministic: the line is fixed, so every run
produces byte-identical output.

The joke: a smartwatch that coaches its owner about weight loss, then
catches him mid-donut. Setup, then a twist that is the point of the line.
"""

import os

JOKE = "I asked my smartwatch how to lose weight \u2014 it said, 'Stop asking me questions while holding a donut.'"

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check a line against the competition gate; return it unchanged."""
    if not isinstance(line, str):
        raise TypeError("line must be a str, got %s" % type(line).__name__)
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the %d-character limit"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def write_entry(path=OUTPUT_PATH, line=JOKE):
    """Validate the line and write it (no trailing newline) to path."""
    validate(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main():
    path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    write_entry(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
