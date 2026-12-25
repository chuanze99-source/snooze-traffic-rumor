#!/usr/bin/env python3
"""One-line excuse for being late to work.

The joke: the snooze button sues the alarm for noise, and traffic
shows up as a witness for the defense.
"""

import os
from pathlib import Path

# The entry line: snooze button vs. alarm, traffic as witness.
LINE = "Sorry I'm late - my snooze button filed a noise complaint against my alarm and traffic testified in its defense."
MAX_CHARS = 140


def main() -> None:
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit is {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
