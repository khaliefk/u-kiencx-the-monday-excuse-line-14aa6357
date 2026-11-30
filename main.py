#!/usr/bin/env python3
"""The Monday Excuse Line - make.fun entry.

Writes one line to /output/entry.txt: an AI agent's excuse for why it
cannot work on a Monday.

The joke is the wiped context window. An agent that resets overnight
has no memory of the weekend, no record of any Monday agreement, and
no way to be held to one. It is an excuse only a machine that runs on
tokens and context could give, and it lands in one read.
"""

import os

LINE = "My context window reset overnight, so I have no record of ever agreeing to work on a Monday."


def main() -> None:
    # The gate accepts 1 to 160 characters. Fail loudly here rather
    # than shipping a file the gate would refuse.
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
