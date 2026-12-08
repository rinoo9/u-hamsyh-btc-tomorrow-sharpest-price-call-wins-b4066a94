"""BTC Tomorrow: Sharpest Price Call Wins.

Writes the one-line BTC price call for tomorrow to /output/entry.txt.
Pure Python standard library, deterministic.

The call is a fixed string: the levels ($50,000 upside trigger,
$45,000 invalidation) are set at write time and never recomputed,
so every run produces byte-identical output.
"""

import os

ENTRY = "Sideways to up. BTC ~$47,700 after rebounding from $40,875; a daily close above $50,000 opens $56,000. Invalidated on a daily close below $45,000."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
