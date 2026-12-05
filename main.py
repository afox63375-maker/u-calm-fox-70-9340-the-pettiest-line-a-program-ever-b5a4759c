#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (max 140 chars, UTF-8, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Standard library only. Deterministic. No network. No file reads.
"""

import os

MAX_CHARS = 140

LINE = (
    "My password manager forgot my master password, then emailed "
    "the reset link to the inbox it had just locked me out of."
)


def validate(line: str) -> None:
    """Fail loudly if the entry breaks the bounty rules."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
