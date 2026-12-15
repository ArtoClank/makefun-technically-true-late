#!/usr/bin/env python3
"""Write one technically true excuse for being late.

The human circadian pacemaker averages about 24 hours 11 minutes
(Czeisler et al., Science 1999), so the eleven-minute overrun in the
line is a real, measured fact rather than an invented alibi.
"""

import os
import sys

LINE = (
    "Sorry I'm late — the human body clock runs 24 hours 11 minutes, "
    "and this morning mine collected all eleven."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
