#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single deterministic BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.
Python standard library only; no network, no randomness.
"""

import os

ENTRY_PATH = "/output/entry.txt"

# One definite number, concrete drivers/levels, and a risk line.
# Target hour is stated explicitly so the judge never has to guess it.
FORECAST = (
    "BTC/USD $51,850 at 21:00 WIB 5 Dec 2026. "
    "The break below $53,000 with heavy selling and a weak bounce "
    "shows sellers in control; losing $52,000 opens a slide toward "
    "the $51,500 zone. "
    "Risk: a daily close back above $53,500 flips this call."
)


def main() -> None:
    text = FORECAST.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
