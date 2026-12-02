"""Entry for make.fun's "Pitch the 1 kg High-Protein Pizza" bounty.

A kilo of pizza that counts as meal prep — the cheat meal and the gym meal
are the same meal now.
Protein, regret-free, by the kilogram.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "One kilo of pizza, 100 grams of protein, zero regrets — the only cheat meal that counts as meal prep."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
