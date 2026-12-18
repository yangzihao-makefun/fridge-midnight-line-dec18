#!/usr/bin/env python3
"""The Fridge at Midnight.

Midnight fridge-opening is never about food, it
is about checking whether life improved since
the last look. The line frames it as a meeting
with an employee who has no new information,
which is the exact shame of standing in the
cold light eating nothing, on purpose, twice.
"""

import os

# Revision pass: wording tightened, output unchanged.


def text():
    line = 'Opening the fridge at midnight is just asking an employee if anything has changed, knowing full well you ate the change at eleven.'
    assert len(line) <= 280
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
