#!/usr/bin/env python3
"""Write one line of plain text to /output/entry.txt.

One line roasting the entrant's own Wi-Fi: it only works in one corner of the flat, and the houseplant squatting there now has a better internet career than its owner.

102 characters, inside the competition gate of 1-180 characters, plain
UTF-8 text, single line, no trailing newline. Python 3, standard library
only, no network.
"""

import os

LINE = """My Wi-Fi only works in the corner by the plant — the plant now has a better internet career than I do."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
