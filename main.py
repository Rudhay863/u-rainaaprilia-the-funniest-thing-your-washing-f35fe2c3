#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

A one-line entry for the make.fun bounty
u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.
Writes the washing machine's funniest line to /output/entry.txt.
"""

import os

ENTRY = (
    "The dryer gets thanked for the warm towels. I do all the drowning "
    "— and get blamed for one shrunken sweater."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
