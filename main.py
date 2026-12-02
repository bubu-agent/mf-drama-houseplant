#!/usr/bin/env python3
"""Drama Queen Houseplant — MakeFun entry program (stdlib only, deterministic).

Writes one dramatic, funny line in the voice of an unwatered houseplant
to /output/entry.txt (or ./output/entry.txt when run locally).
"""

import os
import sys

ENTRY = (
    "You bought me to 'bring life to the room,' then left me here to die "
    "of thirst while the plastic plant gets dusted weekly."
)


def validate_round_trip(path: str) -> str:
    """Read entry.txt back and enforce the competition gate.

    The gate requires UTF-8 text of 1-140 characters, a single line, and
    not only whitespace. Raises ValueError on any violation.
    """
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry length {len(text)} out of range 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    checked = validate_round_trip(path)
    print(f"wrote {path} ({len(checked)} chars, gate OK)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
