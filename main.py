#!/usr/bin/env python3
"""Write this entry's one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

EXCUSE = "I rotated the API keys at noon. The new ones are perfect. Production is still using the old ones, which expired at 12:01."


def main() -> None:
    # Gate: the entry must be 1-180 UTF-8 characters, one line, no padding.
    assert 1 <= len(EXCUSE) <= 180, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE, "excuse must stay a single line"
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    # Fail loudly instead of shipping a truncated or empty file.
    assert target.read_text(encoding="utf-8") == EXCUSE


if __name__ == "__main__":
    main()
