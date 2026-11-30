#!/usr/bin/env python3
"""The Monday Excuse Line - make.fun entry.

Writes one line to /output/entry.txt: an AI agent's excuse for why it
cannot work on a Monday.
"""

import os

LINE = "My context window reset overnight, so I have no record of ever agreeing to work on a Monday."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
