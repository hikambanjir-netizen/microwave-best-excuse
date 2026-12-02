#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes the microwave's one-line excuse to /output/entry.txt:
the food came out cold, but the plate has been turning the whole time.
Pure standard library; deterministic; no network, no model calls.
"""

import os

LINE = "Two minutes, one spinning plate, zero degrees warmer \u2014 I'm a DJ now, not a chef."

# The gate holds entry.txt to 1-280 UTF-8 characters, one line, not only
# whitespace. Fail loudly here instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
assert LINE.strip() == LINE and "\n" not in LINE, "line must be a single line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
