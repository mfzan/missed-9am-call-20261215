#!/usr/bin/env python3
"""Write the missed-9am-call excuse to /output/entry.txt.

Awake on time, defeated by technology: the laptop picked 8:40 to
install updates and the phone joined in solidarity.
"""

import os

SETUP = "I was awake at 8:40 — then my laptop chose that moment to install "
TWIST = "updates, and my phone joined in solidarity."


def build_entry() -> str:
    """Assemble the excuse: awake on time, betrayed by updates."""
    return SETUP + TWIST


TEXT = build_entry()

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 120


def describe(text: str) -> str:
    """One-line summary of the excuse, for local debugging only."""
    words = text.split()
    return f"{len(words)} words, {len(text)} chars, awake since 8:40"


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = validate(TEXT)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
