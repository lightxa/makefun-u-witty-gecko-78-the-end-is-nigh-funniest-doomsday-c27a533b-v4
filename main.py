"""Valentine's Day apocalypse, in a single sentence.

On 14 February 2028 Earth finally reads the breakup text the Moon
sent 4.5 billion years ago, and quietly drifts away. This half of
the module holds that one line and proves it against the gate; the
half below writes it out.

Standard library only. Same result on every run. No network.
"""

import os
from pathlib import Path

# The joke in three clauses, joined so no literal runs long.
_LEAD = "The world ends on 14 February 2028, "
_TURN = "when Earth finally opens the Moon's breakup text "
_TAIL = "from 4.5 billion years ago and drifts away."

ENTRY = _LEAD + _TURN + _TAIL

MIN_LEN = 1
MAX_LEN = 200
MAX_WORDS = 40


def _check_shape(line):
    """Blank, line breaks, length, and word count."""
    if not line.strip():
        raise ValueError("entry is blank")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError("entry must be 1 to 200 characters")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("entry must be at most 40 words")


def _check_one_sentence(line):
    """Exactly one sentence: a single full stop, at the very end.

    The point inside "4.5" is masked first so it never counts as a
    sentence end.
    """
    masked = line.replace("4.5", "45")
    if masked.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def _check_encodable(line):
    """The entry must survive a UTF-8 round trip."""
    line.encode("utf-8")


GATE = (_check_shape, _check_one_sentence, _check_encodable)


def run_gate(line):
    """Run each gate check in order; raise on the first failure."""
    for check in GATE:
        check(line)


if __name__ == "__main__":
    run_gate(ENTRY)
    print("gate passed:", len(ENTRY), "characters")


def _destination():
    """Resolve the output file, creating its folder if needed."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def write_entry():
    """Gate the line, then write it out as UTF-8 text."""
    run_gate(ENTRY)
    target = _destination()
    target.write_text(ENTRY, encoding="utf-8")
    return target


def main():
    """Entry point: write the validated line and say where it went."""
    target = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
