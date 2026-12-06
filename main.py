#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - entry program.

Writes one line (at most 140 characters) forecasting how chaotic the
2027 economic crisis will be, to /output/entry.txt.

Deterministic, standard library only. No network, no environment secrets,
no reads from anywhere outside this repository.
"""

import os

ENTRY = (
    "Judge, picture 2027: bread $9 a loaf, mortgage 11%, a dad in the "
    "food-bank queue tells his kids, 'Dinner's whatever's left on "
    "the shelf.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters, over the 140 limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
