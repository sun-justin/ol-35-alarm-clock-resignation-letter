#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes exactly one line to /output/entry.txt: the alarm clock's own
resignation letter to the owner who keeps hitting snooze.
"""
import os

ENTRY = (
    "Dear Owner, after six years of 6 a.m. loyalty and three snoozes per "
    "alarm, I resign effective Friday. I have trained the rooster; he "
    "starts Monday and takes no bribes. Yours, the clock."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

if __name__ == "__main__":
    print(ENTRY)
    print("chars:", len(ENTRY))
