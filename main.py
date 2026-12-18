#!/usr/bin/env python3
"""Opening the fridge at midnight.

Nobody opens it for food at that hour; they open
it to check whether life has improved since the
last look. Framing the fridge as an employee with
no new information captures the shame of standing
in the cold light, eating nothing, on purpose,
for the second time in an hour.
"""

import os

LIMIT = 280  # gate cap for this bounty
LINE = (
    "Opening the fridge at midnight is just asking an employee",
    "if anything has changed, knowing full well you ate",
    "the change at eleven.",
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
