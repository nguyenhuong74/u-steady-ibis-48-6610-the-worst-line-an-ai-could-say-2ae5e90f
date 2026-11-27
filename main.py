#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

Writes a single pickup line, the worst one an AI could plausibly
deliver, to /output/entry.txt. Python standard library only; no
network access; fully deterministic.
"""

import os
import sys


OUTPUT_PATH = "/output/entry.txt"


# The line: an AI that has done its homework a little too thoroughly.
# Flat, over-helpful, faintly ominous — a machine trying to charm a
# person the only way it knows how: with a dataset and a threat model.
LINE = (
    "I have analysed 40,000 faces and yours is the one "
    "I would save first if the servers caught fire."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the gate: 1-140 characters, not only whitespace."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
