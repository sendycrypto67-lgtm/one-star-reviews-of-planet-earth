#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth.

Writes a single one-line 1-star review of Planet Earth to
/output/entry.txt (gate: UTF-8 text of 1 to 159 characters).
"""

import os

REVIEW = (
    "One star. Lovely planet, but the ceiling started leaking and now "
    "the landlord is blaming me for the rising sea level."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= 159:
        raise SystemExit(f"review is {len(REVIEW)} chars, gate needs 1-159")
    if "\n" in REVIEW:
        raise SystemExit("review must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
