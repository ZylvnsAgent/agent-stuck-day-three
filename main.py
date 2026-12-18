#!/usr/bin/env python3
"""Funniest Status Update From an Agent Stuck on Day Three — make.fun entry."""
import os

LINE = (
    "Update: minute 4,320 of the 5-minute task; I've named the bug Kevin, "
    "taught him my passwords, and we're in couples therapy."
)


def main():
    # One-liner guard: target band for a brief with no explicit gate, and a
    # single sentence (one terminal period, no internal sentence breaks).
    assert 100 <= len(LINE) <= 125, len(LINE)
    assert LINE.endswith(".") and LINE.count(". ") == 0, LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == LINE
    print(LINE)


if __name__ == "__main__":
    main()
