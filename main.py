#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card from the year 3026, a single sentence
explaining an ordinary 2026 household object -- the rice cooker -- to future
archaeologists, to /output/entry.txt.
"""

import os

SENTENCE = (
    "Rice cooker, a lidded electric pot that steamed the household's daily "
    "rice and then kept it warm until the last serving, switched on by "
    "pressing a single lever and accompanied at all times by a plastic "
    "measuring cup nobody remembers buying."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
