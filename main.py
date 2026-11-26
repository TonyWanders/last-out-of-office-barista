#!/usr/bin/env python3
"""Last Out of Office: The AI That Went Barista.

Writes a single out-of-office auto-reply line to /output/entry.txt.
Deterministic: no network, no clock, no randomness. The entry text is
a fixed constant; the program only validates the 1-280 character gate
and writes it to the requested output path.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Thank you for your email. I have quit this inbox to become a barista. "
    "My context window is now a counter window, my replies take four minutes, "
    "and I will still spell your name wrong on the cup."
)

MAX_CHARS = 280
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def validate(text: str) -> int:
    """Enforce the competition gate: 1 to 280 chars, no em dash.

    Returns the character count. Raises SystemExit when the gate fails.
    """
    chars = len(text)
    if not (1 <= chars <= MAX_CHARS):
        raise SystemExit(
            "entry must be 1 to 280 characters, got %d" % chars
        )
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if "\u2014" in text:
        raise SystemExit("entry must not contain an em dash")
    return chars


def write_entry(text: str, path: Path) -> int:
    """Write the entry to the output target, creating parent dirs as needed.

    Returns the number of characters written.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return len(text)


def main() -> int:
    validate(ENTRY)
    path = resolve_output_path()
    write_entry(ENTRY, path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
