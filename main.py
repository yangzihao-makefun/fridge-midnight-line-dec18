#!/usr/bin/env python3
"""Opening the fridge at midnight.

The comedy is the ritual: nobody expects new food to have
appeared, yet the door opens anyway, as if the fridge might
have quietly restocked itself out of pity. Casting the
leftover rice as the bearer of an unchanged report makes
the disappointment bureaucratic, which is funnier than
hunger: a status meeting nobody scheduled, held in cold light.
"""

import os

LIMIT = 280  # gate cap for this bounty
LINE = (
    "I open the fridge at midnight not for food but for a",
    "progress report, and the leftover rice, unchanged since",
    "dinner, files the same disappointing update.",
)


def text():
    line = " ".join(LINE)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
