#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — make.fun entry.

Writes one line of 1-120 characters: the funniest excuse for being
late to work, in the voice of a real person arriving at the office
door — no traffic, no alarm, no flat tyre, just a cat with opinions.
Plain UTF-8 text, no trailing newline.
Standard library only: no network, no model, no randomness.
"""

import os

ENTRY = "Sorry I'm late — my cat locked me out of the flat, so I had to break back in through the neighbour's balcony."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
