#!/usr/bin/env python3
"""Entry program for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (<=160 chars): a 3-ingredient home recipe that tastes
expensive, naming the three ingredients and the one small trick.
Deterministic: the same bytes on every run, no input, no network.
No trailing newline: the file holds exactly the 135-character line.
"""

import os

ENTRY = (
    "Cherry tomatoes, burrata, olive oil \u2014 blister the tomatoes in hot "
    "oil till they burst, spoon over cold burrata; a $28 antipasto for $6."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
