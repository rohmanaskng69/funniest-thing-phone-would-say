#!/usr/bin/env python3
"""Entry for "The Funniest Thing Your Phone Would Say" (make.fun).

The phone has been stuck at 1% for forty minutes. That is not a battery
reading anymore, it is a grudge: the gauge stops being a number and
starts being a petty, personal act of revenge. This script writes the
champion one-liner — the winner of every local-judge duel it entered, six
calls out of six — to /output/entry.txt, word for word as judged.

Pure standard library. No network, no clock, no randomness, no input:
run it a hundred times and the file is the same every time.
"""

import os

LINE = "I've been at 1% for forty minutes. At this point I'm just doing it to spite you."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
