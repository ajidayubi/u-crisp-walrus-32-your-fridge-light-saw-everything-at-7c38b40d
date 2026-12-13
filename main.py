#!/usr/bin/env python3
"""The Light Keeps Receipts.

A fridge light speaks at 3 a.m.: it watched Sunday's meatloaf get
levelled with a spoon, heard the dog get rehearsed as the culprit,
and closes with the turn that the light keeps receipts.

Writes the single entry line to /output/entry.txt (UTF-8, no
trailing newline), deterministically, from any working directory.
"""

import os

ENTRY = (
    "At 3 a.m. I watched you 'level' Sunday's meatloaf with a spoon, "
    "rehearse blaming the dog, and forget the light keeps receipts."
)

OUTPUT_PATH = "/output/entry.txt"

# Elements the fridge-light line must carry: the concrete leftover,
# the mumbled excuse-making, who gets blamed at breakfast, and the
# closing turn.
REQUIRED_ELEMENTS = {
    "leftover": "Sunday's meatloaf",
    "excuse": "rehearse blaming",
    "blame": "the dog",
    "turn": "the light keeps receipts",
}


def validate(entry: str) -> str:
    """Fail loudly if the entry breaks the gate or drops an element."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be a single line without outer whitespace")
    for name, needle in REQUIRED_ELEMENTS.items():
        if needle not in entry:
            raise ValueError(f"entry is missing its {name}: {needle!r}")
    if not entry.endswith(REQUIRED_ELEMENTS["turn"] + "."):
        raise ValueError("the turn must be the final clause")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
