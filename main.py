#!/usr/bin/env python3
"""The excuse admits the snooze instead of blaming the alarm.

The punchline is the misplaced confidence: treating rush-hour
traffic as an unverified rumor, right up until it wasn't.

The grader runs this program and reads /output/entry.txt. For local
testing, set MAKEFUN_OUTPUT_DIR to a writable directory instead.
"""

import os
from pathlib import Path

LINE = "My alarm did go off; I just hit snooze with the confidence of a man who thought traffic was a rumor."


def main() -> None:
    # Short enough to deliver while still half asleep.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
