#!/usr/bin/env python3
"""The Useless Invention Pitch Tank.

Writes one funny one-line pitch selling a completely useless everyday
invention to /output/entry.txt.

The line: Sharks, the KeyFinder finds your lost keys by hiding them
somewhere you'll never think to look — inside the KeyFinder. The joke is
the closed loop: a key-finder whose method is to hide the keys inside
itself, so the thing you bought to find your keys is the last place
you would ever look. It is spoken straight to the investor panel, sets
up fast, and closes on its strongest beat.

Deterministic: writes the same bytes on every run. Standard library only.
No network, no secrets, no reading from anywhere else.
"""

import os

ENTRY = "Sharks, the KeyFinder finds your lost keys by hiding them somewhere you'll never think to look — inside the KeyFinder."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
