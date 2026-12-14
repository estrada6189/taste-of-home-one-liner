#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — write one home recipe line.

The line names a dish (Dad's fried rice) and the one trick that makes it
taste like home (yesterday's rice, cold from the fridge, so the grains
fry apart instead of clumping).
"""

import os
import sys
from pathlib import Path

LINE = (
    "Dad's fried rice: use yesterday's rice, cold from the fridge, so every "
    "grain sizzles apart in smoking oil — my brother swears he's not hungry "
    "until he smells the garlic."
)


def main() -> int:
    # Gate checks: non-blank, a single line, 1-200 characters.
    assert LINE.strip(), "entry line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")

    print(f"Wrote {len(LINE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
