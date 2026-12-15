"""Leave the morning note where the glasses ended up."""

import os

NOTE = (
    "You left your glasses by the sink again. "
    "I put them on the toothpaste so you'd find both. "
    "Love you, blurry."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
