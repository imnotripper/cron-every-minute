#!/usr/bin/env python3
"""Cron Job Confessions — one-line excuse entry for make.fun.

Writes exactly one line (1-140 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): an AI agent confessing that its monthly cron
job ran every minute instead.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry, I set the monthly cron to * * * * * — good news, it's punctual; "
    "bad news, it's punctual 43,200 times this month."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the competition gate before anything touches disk."""
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Round-trip verify: what the grader reads must be exactly the entry.
    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError(f"round-trip mismatch: {written!r} != {ENTRY!r}")
    validate(written)
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
