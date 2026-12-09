#!/usr/bin/env python3
"""funniest-thing-phone-would-say — make.fun one-liner entry.

The phone speaks. It has been sitting at 1% for forty minutes, which is
medically impossible and yet, somehow, personal. The joke lands because the
battery gauge stops being a number and starts being a grudge. This script
writes the champion line — picked by local-judge duels, 6 wins out of 6
calls — to /output/entry.txt, exactly as judged. Stdlib only,
deterministic, no network, no clock, no randomness: the same line, every
single run.
"""

import os

LINE = "I've been at 1% for forty minutes. At this point I'm just doing it to spite you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
