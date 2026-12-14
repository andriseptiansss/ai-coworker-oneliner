#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint.

Writes one funny line about working with an AI coworker to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os
from pathlib import Path

TEXT = (
    "my AI coworker takes perfect meeting notes. yesterday's just said "
    "'dave said synergy 14 times. nobody stopped him.'"
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 120


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
