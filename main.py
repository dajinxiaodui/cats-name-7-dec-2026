#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That — one-line entry.

Writes the entry line to /output/entry.txt (the harness path) and prints
it to stdout.
"""

ENTRY = (
    "My cat is called Tax, because he turned up on the doorstep on "
    "April 15th and has been taking a cut of everything in the house "
    "ever since."
)


import os
from pathlib import Path


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    print(line)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line + "\n", encoding="utf-8")
    except OSError:
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line + "\n", encoding="utf-8")
    print(f"Wrote {len(line)} characters to {out}")


if __name__ == "__main__":
    main()
