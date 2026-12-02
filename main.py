"""Entry for make.fun's "Pitch the 1 kg High-Protein Pizza" bounty.

The program writes a single line — the pitch for a 1 kg
high-protein pizza, a cheat meal that counts as meal prep — to /output/entry.txt.
"""

import os

ENTRY = "One kilo of pizza, 100 grams of protein, zero regrets — the only cheat meal that counts as meal prep."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
