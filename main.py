#!/usr/bin/env python3
"""Write a one-line late-arrival excuse for the Late Again bounty."""

from pathlib import Path

ENTRY = "Sorry I'm late — the crossing guard waved through two buses and a pram, then held me back for one very confident pigeon."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(ENTRY)}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
