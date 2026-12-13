"""Write the one-line Yelp-review entry to /output/entry.txt."""

import os

ENTRY = (
    "★☆☆☆☆ He hoarded 312 healing potions 'for the final boss,' "
    "then died holding every one. Five stars for the loot: it survived. I didn't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
