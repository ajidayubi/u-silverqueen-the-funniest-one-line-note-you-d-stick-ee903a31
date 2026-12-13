#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt.

The note is a single line a partner would actually stick on the mirror:
a compliment, a small visual joke only a bathroom mirror can deliver,
and coffee already on. Pure standard library, fully deterministic.
"""
import os

NOTE = (
    "Morning, gorgeous. The mirror says you're glowing; "
    "I say it's toothpaste on your chin. Coffee's on — love you."
)


def check_gate(note):
    """Mirror the sealed gate: one line, 1 to 140 characters, not blank."""
    assert "\n" not in note, "note must be a single line"
    assert 1 <= len(note) <= 140, "note must be 1..140 characters"
    assert note.strip(), "note must not be only white space"


def main():
    check_gate(NOTE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()
