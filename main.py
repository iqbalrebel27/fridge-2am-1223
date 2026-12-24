#!/usr/bin/env python3
"""Guarding the Empty Plate — a smart fridge confesses at 2 a.m.

One fixed English line, thirteen words, checked against both the
character gate and the word gate before it is saved as entry.txt.
The cheesecake is gone; only the guarded empty plate remains.
Pure standard library; nothing here touches the network.
"""

from pathlib import Path
import os

CONFESSION = (
    "I guarded the cheesecake until 2 a.m. Then I guarded the "
    "empty plate."
)
CHAR_LIMIT = 100
WORD_LIMIT = 14
BRIEF = "At 2 a.m. I guarded the empty plate."


def normalise(raw):
    """Return the text with all whitespace runs collapsed."""
    return " ".join(raw.split())


def within_gates(text):
    """True when the line fits the character and word ceilings."""
    words = text.split()
    return (
        0 < len(text) <= CHAR_LIMIT
        and len(words) <= WORD_LIMIT
        and "\n" not in text
    )


def places_to_write():
    """Where entry.txt might be read from, most specific first."""
    spots = []
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        spots.append(Path(override))
    spots.append(Path("/output"))
    spots.append(Path("output"))
    spots.append(Path("."))
    files = []
    for spot in spots:
        path = spot / "entry.txt"
        if path not in files:
            files.append(path)
    return files


def save_everywhere(text):
    """Write the confession to each reachable spot, quietly."""
    payload = text + "\n"
    for path in places_to_write():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(payload, encoding="utf-8")
        except OSError:
            continue


def main():
    text = normalise(CONFESSION)
    if not within_gates(text):
        text = BRIEF
    save_everywhere(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
