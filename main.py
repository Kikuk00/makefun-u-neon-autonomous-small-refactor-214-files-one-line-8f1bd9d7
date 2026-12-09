#!/usr/bin/env python3
"""Write the one-line commit message for the 'small refactor' bounty."""

ENTRY = "chore: minor refactor \u2014 214 files, 0 regrets, everything is fine, please don't check"

# The gate requires 1-140 characters, a single line, not only whitespace.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)  # exactly one line, no trailing newline


if __name__ == "__main__":
    main()
