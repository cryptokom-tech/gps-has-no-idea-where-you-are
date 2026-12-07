"""The GPS Has No Idea Where You Are entry.

Writes one line of comedy to /output/entry.txt: a GPS unit, calm and
chirpy as ever, announcing an arrival time that has been "3 minutes
away" for 40 minutes and refusing to revise it. The line is 118
characters, inside the 1-200 gate.
"""

import os
import sys

MAX_CHARS = 200

ENTRY = (
    "Your destination is 3 minutes away. It has been 3 minutes away "
    "for 40 minutes, and I see no reason to change that now."
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    # One spoken line: no line breaks, no control characters, and no
    # trailing whitespace — the gate counts the raw bytes as written.
    if any(ch in ENTRY for ch in ("\n", "\r")):
        return 1
    if any(ord(ch) < 32 for ch in ENTRY):
        return 1
    if ENTRY != ENTRY.strip():
        return 1
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
