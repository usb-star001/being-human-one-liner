"""Writes one product review of being human to /output/entry.txt.

The review is a single sentence of 14 words (80 characters) that closes
with its one-star rating, split inside the joke: the pinky toe earns its
star for accuracy, and none for comfort.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "Pinky toe navigates by table leg; one star for accuracy, none for comfort: ★☆☆☆☆"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
