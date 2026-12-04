#!/usr/bin/env python3
"""Bitcoin price call entry: writes the forecast to /output/entry.txt."""
import os

ENTRY = "BTC/USD $51,850 at 21:00 WIB, 5 Dec 2026. Price broke below $53,000 on heavy selling and the bounce was weak, so sellers are in control. Losing $52,000 opens a slide toward the $51,500 zone. A daily close back above $53,500 would flip this call."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
