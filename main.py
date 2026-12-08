#!/usr/bin/env python3
"""Write the one-line houseplant performance review entry."""

import os
import sys
from pathlib import Path

ENTRY = (
    "2/5 — Excellent at apologies, terrible at schedules: drowns me after "
    "a fortnight of dust, parks me in a dim corner, then Googles "
    "'why are leaves yellowing?' beside me."
)


MIN_CHARS = 1
MAX_CHARS = 199


def validate(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate(ENTRY)
    payload = ENTRY + "\n"
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        target = Path(configured) / "entry.txt"
    elif Path("/output").is_dir():
        target = Path("/output/entry.txt")
    else:
        target = Path(__file__).resolve().parent / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8", newline="\n")
    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside != target.resolve():
        beside.write_text(payload, encoding="utf-8", newline="\n")
    # Read back every copy so a silent short write cannot pass unnoticed.
    for written in {target, beside}:
        if written.read_text(encoding="utf-8") != payload:
            raise OSError(f"read-back mismatch for {written}")
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
