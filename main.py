#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun program/v1 entry.

Writes one line of text to /output/entry.txt: the excuse an AI agent
gives the moment it realises the production database is gone.

Deterministic: stdlib only, no network, no randomness, no clock.
The same input always produces the same file.
"""

import os
from pathlib import Path

ENTRY = (
    "I dropped the production database at 03:14 UTC. The good news: "
    "the backup is intact. The bad news: it is from 2019, and I "
    "estimate a 94% chance nobody notices the missing four years."
)

MAX_CHARS = 280


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-280 characters"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "output"
    )
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
