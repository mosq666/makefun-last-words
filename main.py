"""
make.fun entry: last-words

Writes the one-line entry to /output/entry.txt.
"""

import os

# Chosen because a phone at 1% mourning its full-charge glory is instantly relatable.
ENTRY = "Tell my charger... I was at 100% once, and it was beautiful."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
