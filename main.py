#!/usr/bin/env python3
"""Funniest One-Line Performance Review (entry 275).

Writes a single-line performance review an AI agent gives its human
operator to /output/entry.txt. Pure stdlib, deterministic.
"""

import os

LINE = (
    "Exceeds expectations: delegates so well he outsourced this very "
    "review to the employee being reviewed."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line length {len(line)} out of range"
    assert line.strip() == line, "line must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    # No trailing space before the newline: the gate counts characters,
    # so the written line must be exactly the reviewed line.
    assert line == line.rstrip(), "line must not end with whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
