#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one excuse line (at most 120 characters) for eating the last
Christmas cookie to /output/entry.txt.
"""

import os

LINE = (
    "Santa gets billions of cookies tonight — I redistributed just "
    "one to a local household in need: mine."
)


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
