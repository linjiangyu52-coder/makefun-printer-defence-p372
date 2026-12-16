"""The Printer's Defence — one-line entry.

Angle: the printer does not blame paper, toner, or timing. It treats
the jam as a protest against being excluded: the document opens with
'as discussed', yet the machine that must produce it was never in the
meeting. Specific, first-person, and self-incriminating enough to be
an excuse rather than a complaint.
"""

import os
import re
from pathlib import Path

LINE = "I jammed five minutes before the deadline because page one opened with 'as discussed' and I was never in that meeting."


def check(line: str) -> str:
    """Validate the competition constraints before writing anything."""
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert not re.search(r"https?://|www\.", line, re.IGNORECASE), "no links allowed"
    return line


def main() -> None:
    line = check(LINE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
