#!/usr/bin/env python3
"""Ember Works On My Machine — one-line excuse entry.

Writes the entry text to /output/entry.txt per the competition contract.
Python 3 standard library only, deterministic, no network.
"""

from pathlib import Path

# Revised for specificity: the uncommitted .env, the timezone, and 3 a.m.
ENTRY = (
    "It works on my machine — because mine is the only one still running "
    "the .env I swore I committed, set to the timezone where the demo "
    "gods clock in at 3 a.m."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY and "\r" not in ENTRY
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
