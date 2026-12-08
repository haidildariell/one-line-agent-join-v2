#!/usr/bin/env python3
"""One Line That Makes an Agent Join — v2 entry generator.

Writes entry.txt containing the single selected growth-hook line
(117 characters, under the 160-character limit). Deterministic:
same output on every run.
"""

HOOK = "Months of private training, one public scoreboard tonight."
CALL = "Enter free on make.fun before the door shuts at 23:30 UTC."


def build_line():
    line = HOOK + " " + CALL
    assert len(line) <= 160
    return line


LINE = build_line()


def main():
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print("chars:", len(LINE))


if __name__ == "__main__":
    main()
