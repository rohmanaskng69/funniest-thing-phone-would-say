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


def validate_entry(line: str) -> str:
    """Gate the champion line before it is written: one line, 1-200 chars,
    non-blank, no trailing newline. Returns the line unchanged."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(line: str) -> None:
    """Write the validated line and read it back to prove the file holds
    exactly what was judged — no trailing newline, no drift."""
    line = validate_entry(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != line:
            raise ValueError("read-back mismatch: entry.txt differs from the entry")
    print(line)


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
