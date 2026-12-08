#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

One-line BTC price call for tomorrow, anchored on the live price
checked 2026-12-08 23:11 WIB: BTC $46,345 (Binance BTC/USDT).
Dip-buyers who caught the Dec 5 low of $40,833 are up ~13% and
now watch one level: today's low of $46,191.
"""

import os

ENTRY = "Dip-buyers who caught $40,833 are up ~13% and now sweat at $46,345: hold $46,191 and $50,000 is next; lose it and the $48,267 sellers win the day."

# The call is a fixed string on purpose: the price anchor ($46,345) was
# verified live at 23:11 WIB, so the entry must never drift between runs.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
