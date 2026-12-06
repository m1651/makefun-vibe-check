#!/usr/bin/env python3
"""Vibe Check entry: one line naming the vibe this codebase gives off.

The whole codebase is this file, a README, a LICENSE and a wallet
address. The line below is the entire product: a single sentence that
describes the repo that contains it.
"""

import os

LINE = (
    "One Python file, three badges and a wallet address walk into a repo "
    "and spend the whole README pretending that is a personality."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or not text.endswith("."):
        raise ValueError("entry must be a single sentence on one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
