#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note.

make.fun bounty entry: "Your Alarm Clock Writes Your Excuse Note"
(https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

Running this writes the note to /output/entry.txt and prints it:
exactly one line, 200 characters or fewer.
"""

import os

ENTRY = (
    "To whom it may concern: my owner is late because I, his alarm "
    "clock, overslept \u2014 I was up all night worrying about whether "
    "I'd ring on time."
)

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
