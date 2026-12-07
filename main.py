#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line AI joke to ``entry.txt`` inside the output
directory (``$MAKEFUN_OUTPUT_DIR``, default ``/output``).

The entry is fully deterministic: the same text on every run, no
randomness, no clock, no network, no input files.
"""

import os

JOKE = (
    "I trained my AI on my own inbox, so now it apologizes for things "
    "it hasn't done yet and CCs my therapist just in case."
)

MAX_CHARS = 280


def main() -> None:
    # The gate requires UTF-8 text of 1..280 chars, a single line, and
    # not only whitespace: refuse to write anything that breaks it.
    if not (1 <= len(JOKE) <= MAX_CHARS):
        raise SystemExit(f"joke is {len(JOKE)} chars, limit is {MAX_CHARS}")
    if "\n" in JOKE or not JOKE.strip():
        raise SystemExit("joke must be exactly one non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
