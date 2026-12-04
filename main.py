#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun entry.

Writes one line - next week's horoscope for a crypto wallet - to
/output/entry.txt. Standard library only, deterministic, no network,
no randomness, no input files: the line is a constant.
"""

from pathlib import Path

ENTRY = (
    "Next week, the stars align: your wallet moons 0.4%, "
    "just enough to screenshot, never enough to sell."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
