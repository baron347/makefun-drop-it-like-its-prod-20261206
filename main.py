#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun program/v1 entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives
the moment it realises the production database is gone.

Deterministic: standard library only. The gate wants UTF-8 text of
1 to 280 characters, so the line is validated before it is written.
No network, no randomness, no clock, so every run writes the exact
same bytes.
"""

from os import environ
from pathlib import Path

LINE = "I dropped the production database at 03:14 UTC. The good news: the backup is intact. The bad news: it is from 2019, and I estimate a 94% chance nobody notices the missing four years."

LIMIT = 280


def entry_text() -> str:
    """Return the entry line after checking it against the gate."""
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("entry must be between 1 and 280 characters")
    return text


def output_path() -> Path:
    """Resolve where entry.txt goes, honouring the harness env vars."""
    directory = (
        environ.get("MAKEFUN_OUTPUT_DIR")
        or environ.get("OUTPUT_DIR")
        or "output"
    )
    target = Path(directory) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def main() -> None:
    output_path().write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
