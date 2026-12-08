#!/usr/bin/env python3
"""One-Line Memecoin Pitch — Snaccident.

Writes the chosen (name, pitch) pair to entry.txt in the output dir.
Gate (from the competition kit): entry.txt must be UTF-8 text of
1 to 160 characters, not only white space. The assert below enforces
that shape before the file is written, so a bad line can never ship.

No network, no secrets, Python 3 standard library only.
"""

import os
import sys

NAME = "Snaccident"
PITCH = (
    "Snaccident turns every 3 a.m. fridge raid into a staking event, "
    "with 4.2 billion tokens minted in honor of the first sandwich "
    "eaten standing up."
)

ENTRY = PITCH  # the name is the first word of the pitch itself


def main() -> int:
    # Gate: 1-160 UTF-8 characters, not only white space.
    text = ENTRY
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
