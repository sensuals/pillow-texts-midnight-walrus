#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight entry.

Writes one short funny line, the midnight text from the pillow to the
person sleeping on it, to /output/entry.txt. The line is fixed, so two
runs always write identical bytes. Standard library only, no network.
"""

import os
from pathlib import Path

LINE = (
    "You whispered 'just one episode' into me at midnight. "
    "I have now seen three seasons."
)

OUTPUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry line must be 1 to 140 characters")
    if not LINE.strip():
        raise ValueError("entry line must not be only white space")
    if not LINE.endswith("."):
        raise ValueError("entry line must end with a period")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
