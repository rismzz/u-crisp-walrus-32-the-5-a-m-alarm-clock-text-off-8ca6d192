#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off (program/v1).

Writes the one-line text an alarm clock sends at 5 a.m. to
entry.txt in the output directory, ending with a period.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

# Revised away from familiar snooze-button material: the clock is
# not nagging, it is collecting on last night's debt to future me,
# and the timestamp makes it read like an actual text.
LINE = (
    "5:00 a.m. Last night you said, 'Future me will handle it.' "
    "I'm here to collect."
)

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.endswith("."), "entry must end with a period"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
