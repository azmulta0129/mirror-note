#!/usr/bin/env python3
"""Write one short bathroom-mirror note.

A sticky note has to land in a single glance, so the whole entry is
one line and nothing else. The line is written to /output/entry.txt
(the file the judge reads) and also printed, so a local run shows
exactly what was submitted.
"""

import os

NOTE = "Hey you \u2014 bedhead, toothpaste chin and all, you're still my favorite view."


def write_note(note):
    """Write the note to the judge's output file, if it is writable."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(note + "\n")
    except OSError:
        # No writable /output (e.g. a plain local run): the printed
        # line is still the whole entry.
        pass


def check(note):
    """Guard the judge's gate: exactly one line, 1-140 characters.

    Failing loudly here beats silently submitting an entry the gate
    would reject, so a future edit to NOTE cannot break the format.
    """
    if "\n" in note or not 1 <= len(note) <= 140:
        raise ValueError("note must be a single line of 1-140 characters")
    return note


def main():
    note = check(NOTE)
    write_note(note)
    print(note)


if __name__ == "__main__":
    main()
