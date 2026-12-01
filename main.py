#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a cat's voice, to /output/entry.txt.
No network, no secrets, no input: the line is a constant in this file.
"""

from pathlib import Path

LINE = "I knocked your glass off the table for science, and you still haven't published my findings \u2014 some lab assistant you are."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
