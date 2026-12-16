"""The Printer's Defence: one line, spoken by the printer itself.

The brief asks for the office printer's own excuse, in the first
person, after it jammed five minutes before the big deadline.
The saturated angles in this field are page hostages, eaten pages,
fainting, strikes and stage fright, so this line takes a different
one: the printer objecting to being quoted from a meeting it never
attended.
"""

import os
from pathlib import Path

LINE = (
    "I jammed five minutes before the deadline because page one "
    "opened with 'as discussed' and I was never in that meeting."
)


def check(line: str) -> None:
    """Hold the line to the gate: one line, 1 to 200 characters."""
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    assert "http" not in line.lower()


def main() -> None:
    check(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
