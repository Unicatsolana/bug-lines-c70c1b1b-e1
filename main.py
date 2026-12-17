#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt.

The bounty gate accepts UTF-8 text of 1 to 200 characters that is not
only white space. The line reports face unlock as broken while the
reporter is wearing a Halloween mask and refuses to remove it, so the
blunder is the reporter's own and the turn lands on the last words.
Standard library only.
"""

import sys
from pathlib import Path

ENTRY = (
    "Face unlock is broken: it worked until I put on this Halloween "
    "mask, and I'm not taking it off"
)

MAX_CHARACTERS = 200


def validate_entry(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARACTERS} characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line, with no line breaks")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    for char in entry:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError(f"entry contains control character U+{ord(char):04X}")


def main() -> None:
    validate_entry(ENTRY)

    if len(sys.argv) > 2:
        raise SystemExit(f"usage: {sys.argv[0]} [output_dir]")
    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
