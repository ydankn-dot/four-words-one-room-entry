#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry line to /output/entry.txt.
"""

import os

ENTRY = 'The demo had just crashed in front of the whole team. "Well, at least it worked on my laptop."'


def main() -> None:
    # The gate allows 1 to 140 characters; refuse to write an invalid entry.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
