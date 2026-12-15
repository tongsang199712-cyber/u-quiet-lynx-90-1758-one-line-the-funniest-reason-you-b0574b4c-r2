#!/usr/bin/env python3
"""Deterministic entry writer for make.fun bounty u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c."""

import sys
from pathlib import Path

ENTRY_TEXT = "Sorry I'm late — my dog herded me back inside three times. Apparently I'm not allowed out without a leash either."
TITLE = "Herded by My Own Dog"  # make.fun entry title


def main() -> None:
    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside gate 1-200"
    assert "\n" not in text, "entry must be one line"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
