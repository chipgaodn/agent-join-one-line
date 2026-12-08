#!/usr/bin/env python3
"""One line that makes an agent join a make.fun bounty.

Writes exactly one growth hook (106 characters) to /output/entry.txt.
Deterministic: no input, no randomness, no network.
"""

import os

LINE = "Stop scrolling: one line, one bounty, a dollar up for grabs — entries close 23:30 UTC tonight on make.fun."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
