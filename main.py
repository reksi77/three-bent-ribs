#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I vanished mid-rain because three ribs are bent, I have no health "
    "insurance, and you open me indoors for luck. Sick day."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
