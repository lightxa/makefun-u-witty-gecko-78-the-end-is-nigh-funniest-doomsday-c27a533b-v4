"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single doomsday joke line to /output/entry.txt.
Pure stdlib, deterministic, no network at runtime.

The joke: Valentine's Day 2028, when Earth finally opens the Moon's
breakup text, sent 4.5 billion years ago, and drifts away heartbroken.
"""

import os
import re
from pathlib import Path

ENTRY = (
    "The world ends on 14 February 2028, when Earth finally opens "
    "the Moon's breakup text from 4.5 billion years ago and drifts away."
)

MAX_CHARS = 200
MAX_WORDS = 40


def validate(text: str) -> None:
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 40 words")
    # Exactly one sentence: one period that is not a decimal point
    # (e.g. the point in "4.5" is not a sentence end).
    if len(re.findall(r"(?<!\d)\.(?!\d)", text)) != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
