#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: a quantum computer asks its qubits how they are doing and
discovers the most relatable feeling in the universe — being fine and
not fine at the same time. The joke lands on the turn, not on jargon:
superposition as everyday ambivalence, in the machine's own curious
voice. No Schrödinger's cat, no "dead and alive" — the field is full
of those; this one lets the computer feel something instead.

Python standard library only. No network, no input files, no secrets.
"""

import os
import sys

LINE = (
    "I asked my qubits how they were doing. "
    "They said fine and not fine at the same time "
    "\u2014 and honestly, I have never related to anything more."
)

MAX_CHARS = 280


def main() -> int:
    # Collapse any accidental double spacing so the line always lands
    # as one clean sentence; the gate counts every character.
    text = " ".join(LINE.split())
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the 280 limit", file=sys.stderr)
        return 1
    if text.count("\n") != 0:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate reads the file as-is, so the text
    # on disk is exactly the joke, nothing extra for the judge to trip on.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
