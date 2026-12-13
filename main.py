#!/usr/bin/env python3
"""Write the one-line Bitcoin price call to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Bitcoin closes Friday Dec 18 at $49,240: U.S. spot ETFs pulled in "
    "$571.3M last week, their first inflow week after six outflows, and "
    "that bid lifts dips."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or not ENTRY.strip() or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one non-blank line with no padding")
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
