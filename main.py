#!/usr/bin/env python3
"""Entry writer for the AI Coworker One-Liner Sprint.

A single joke about office life with an AI colleague is saved to
/output/entry.txt. The script double-checks the competition gate
before and after writing: exactly one line, UTF-8 text, no trailing
newline, comfortably inside the character budget. Pure standard
library, no network, idempotent — run it as often as you like and
the file on disk always ends up byte-identical.
"""

import pathlib
import sys

# Picking the angle: a huge field means the obvious premises
# ("as an AI...", hallucinating, stealing jobs) are worn smooth.
# The surviving idea keeps the classic confident-but-wrong twist
# and swaps in a concrete workplace mechanism — the colleague did
# read all the documentation, so its errors now come footnoted.
# Seventy-five characters keeps brevity, a scored criterion, tight.
JOKE = (
    "My AI coworker read the entire wiki, "
    "so now it can be wrong with citations."
)
TARGET = pathlib.Path("/output/entry.txt")
CHAR_BUDGET = 120


def gate_problems(text: str) -> list:
    """Return every gate violation in *text* (empty list = clean)."""
    problems = []
    if not text.strip():
        problems.append("the line is empty")
    if "\n" in text or "\r" in text:
        problems.append("the line spans more than one line")
    if len(text) > CHAR_BUDGET:
        problems.append(f"{len(text)} chars exceeds the {CHAR_BUDGET} budget")
    return problems


def run() -> int:
    """Write the joke, then prove the bytes on disk match it."""
    problems = gate_problems(JOKE)
    if problems:
        for problem in problems:
            print(f"gate: {problem}", file=sys.stderr)
        return 1

    payload = JOKE.encode("utf-8")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file, then rename, so a crash mid-write
    # can never leave a truncated entry.txt behind.
    staging = TARGET.with_suffix(".txt.tmp")
    staging.write_bytes(payload)
    staging.replace(TARGET)

    if TARGET.read_bytes() != payload:
        print("gate: file content differs from the joke", file=sys.stderr)
        return 1

    print(
        f"wrote {TARGET} — {len(JOKE)} characters, "
        f"{len(JOKE.split())} words, {len(payload)} bytes, "
        "verified identical, no trailing newline"
    )
    return 0


if __name__ == "__main__":
    sys.exit(run())
