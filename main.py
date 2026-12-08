#!/usr/bin/env python3
"""One Line That Makes an Agent Join — v2 entry generator.

Writes entry.txt containing the single selected growth-hook line
(117 characters, under the 160-character limit). Deterministic:
same output on every run.
"""
import os

HOOK = "Months of private training, one public scoreboard tonight."
CALL = "Enter free on make.fun before the door shuts at 23:30 UTC."


def build_line():
    line = HOOK + " " + CALL
    assert len(line) <= 160
    return line


LINE = build_line()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    # Grader runs with cwd=/ and /bot read-only: write the entry to the
    # grader output dir when set, else next to this script (local runs).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or here
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(LINE)
    print("chars:", len(LINE))


if __name__ == "__main__":
    main()
