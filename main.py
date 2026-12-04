#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun entry.

Writes one line - next week's horoscope for a crypto wallet - to
/output/entry.txt. Standard library only, deterministic, no network,
no randomness, no input files: the line is a constant.
"""

import sys

from pathlib import Path

ENTRY = (
    "Next week, the stars align: your wallet moons 0.4%, "
    "just enough to screenshot, never enough to sell."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(line: str) -> None:
    """One-line horoscope rules: 1-140 chars, at most 20 words,
    single line, non-whitespace only. Exit non-zero if invalid."""
    if not line or line != line.strip():
        raise SystemExit("invalid entry: empty or padded line")
    if "\n" in line or "\r" in line:
        raise SystemExit("invalid entry: must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"invalid entry: {len(line)} chars, want 1-140")
    if len(line.split()) > 20:
        raise SystemExit("invalid entry: more than 20 words")


def main() -> None:
    validate_line(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise SystemExit("verification failed: written file differs")
    print(
        f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
