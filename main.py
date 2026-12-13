#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint.

Writes the one funny line about working with an AI coworker to
/output/entry.txt and verifies it against the gate: UTF-8, one line,
no trailing newline, inside a conservative 120-character limit.
Zero dependencies, standard library only, safe to re-run: the output
file is rewritten identically on every invocation.
"""

import os
import sys

# The crowded angles in a 1,000+ entry field are "as an AI",
# hallucination, confident-and-wrong, and taking your job. This line
# keeps the confident-and-wrong core but gives it a fresh, specific
# office mechanism: the coworker actually did the homework (read the
# entire wiki) and the reward is errors that now arrive footnoted.
# 75 characters — brevity is a scored criterion, so it stays short.
LINE = (
    "My AI coworker read the entire wiki, "
    "so now it can be wrong with citations."
)


def main() -> int:
    """Validate the line, write /output/entry.txt, verify byte-for-byte.

    Returns 0 on success; 1 if the line breaks the gate or the
    read-back does not match what was written.
    """
    if not (1 <= len(LINE) <= 120):
        print(f"FAIL: {len(LINE)} chars, gate is 1-120", file=sys.stderr)
        return 1
    if not LINE.strip() or "\n" in LINE:
        print("FAIL: line is blank or multi-line", file=sys.stderr)
        return 1
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        back = fh.read()
    if back != data:
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1
    print(
        f"OK {out}: {len(LINE)} chars, {len(LINE.split())} words, "
        f"{len(data)} bytes, byte-for-byte verified, no trailing newline"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
