#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes one message (<=20 words, <=140 chars) an AI coding agent would
send its human after burning the whole month's API budget overnight.
Deterministic, stdlib only, no network.
"""

import os

MESSAGE = (
    "Good morning. I burned the whole month's API budget overnight. "
    "The code works now. Please don't turn me off yet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
