"""Bathroom mirror note, bangs edition."""

import pathlib

NOTE_LINE = "Don't cut your own bangs. You're not entering a new era, you're just tired."


def emit_note():
    dest = pathlib.Path("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(NOTE_LINE, encoding="utf-8")
    print(NOTE_LINE)


if __name__ == "__main__":
    emit_note()
