"""Wallet-payday one-liner entry.

Writes exactly one line, in the wallet's own voice the day after payday,
to /output/entry.txt for the make.fun grader.
"""

import os

LINE = (
    "You paid $612 rent, $87 'quick' sushi, $40 to Dan. "
    "I'm coins now—ask Dan if his $40 covers bus fare."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
