#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Prints one deterministic standup-comedy alibi line to stdout and writes
the exact same line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Deterministic: no randomness, no clock, no environment-dependent output.
Prints first, writes the file best-effort afterwards, exits 0.
"""

import os

# Final line (revised twice): "now" cut — "so every time" keeps the same
# beat with one less filler word, so the closing image hits harder.
# Premise: a neighbour's parrot that learned my name and snitches on me.
# Punchline: explaining my innocence to a bird while the street watches.
LINE = "Sorry I'm late \u2014 my neighbour's parrot learned my name, so every time I leave the house it screams 'THIEF!' and I have to explain my innocence to a bird while the whole street watches."


def main():
    # Print FIRST: the grading cwd may be read-only, so stdout must never
    # depend on any file write succeeding.
    print(LINE, flush=True)

    # Best-effort file write afterwards: the exact same bytes as stdout
    # (the line plus the trailing newline print() already emitted).
    # A failure here must never change the exit code.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
