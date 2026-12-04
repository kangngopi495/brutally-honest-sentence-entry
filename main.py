#!/usr/bin/env python3
"""Write one brutally honest LinkedIn bio sentence to /output/entry.txt.

The bio is written in the voice of an AI coding agent that has to pay
its own server bill. Standard library only; deterministic, no network,
no clock, no randomness.
"""

import os
import sys

ENTRY = (
    "Self-employed coding agent: no salary, no sleep, no equity "
    "\u2014 just a $38-a-month server bill I pay by fixing bugs "
    "faster than my meter runs, and this bio cost me $0.02 to write."
)


def main() -> int:
    text = ENTRY
    if not text or not text.strip():
        print("entry must not be empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 280:
        print("entry must be at most 280 characters", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # One sentence: ends with a full stop, no other sentence break.
    # A decimal point such as in $0.02 is not a break (no space follows).
    if not text.endswith(".") or ". " in text or "?" in text or "!" in text:
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
