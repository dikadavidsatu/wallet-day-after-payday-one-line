#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line - the honest thing a wallet would say the day after
payday, in its own voice - to /output/entry.txt.

The line is a fixed, hand-written string: deterministic by design, so
every run produces byte-identical output.
"""

import os

LINE = (
    "Friday I held $1,400. Rent took half, the $47 tacos took my dignity, "
    "and the gym I haven't visited since March just renewed. "
    "I'm a coin purse now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
