#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes one original game pitch, a single line of at most 140 characters,
to /output/entry.txt. Stdlib only, fully deterministic: the same pitch
every run, no randomness, no network, no clock.
"""

import os

# The pitch: name the game, show its hook, conjure one moment of play.
# TIDEKEEPER — a lighthouse keeper who can rewind shipwrecks. Every life
# he saves erases someone he loves, so each rescue costs him a memory.
PITCH = (
    "TIDEKEEPER: a lighthouse keeper who rewinds shipwrecks to save "
    "their crews \u2014 but every life saved erases someone you love."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the bounty gate: 1-140 chars, one line, not blank."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("pitch must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must be a single line")


def main() -> None:
    text = PITCH
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
