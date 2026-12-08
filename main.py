#!/usr/bin/env python3
"""Emit a one-line houseplant review to the configured output folder."""
import os
import sys
from pathlib import Path

REVIEW = (
    "2/5 \u2014 Excellent at apologies, terrible at schedules: "
    "drowns me after a fortnight of dust, parks me in a dim corner, "
    "then Googles 'why are leaves yellowing?' beside me."
)
CHAR_LIMIT = 199

def check_text(text):
    if "\n" in text or "\r" in text:
        raise ValueError("review must occupy exactly one line")
    if not text.strip() or text != text.strip():
        raise ValueError("review must not be blank or padded")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"review is {len(text)} chars, limit is {CHAR_LIMIT}")

def destination():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured).expanduser() / "entry.txt"
    shared = Path("/output")
    if shared.is_dir():
        return shared / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"

def main():
    check_text(REVIEW)
    payload = REVIEW + "\n"
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    encoded = payload.encode("utf-8")
    target.write_bytes(encoded)
    if target.read_bytes() != encoded:
        raise RuntimeError("read-back bytes did not match the payload")
    sys.stdout.write(payload)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
