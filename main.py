#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a houseplant sends its owner after a week without
water to entry.txt: one line, 74 characters, 14 words. The complaint turns
on one mechanism — the plant survived the week on spite and condensation,
then bills the owner for a monsoon and calls him a coward. Direct
text-message voice, deadpan accusation, twist word last; no plea, no pun,
no recycled plant joke.
"""

import os
from pathlib import Path

LINE = (
    "I survived a week on spite and condensation. "
    "You owe me a monsoon, coward."
)


def main() -> None:
    # Fail loudly rather than emit a gate-invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert len(LINE.split()) <= 20, "line must be at most 20 words"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Exactly one line, no trailing newline: the gate counts characters.
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
