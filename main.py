#!/usr/bin/env python3
"""Write one short bathroom-mirror note.

The whole program is intentionally tiny: a sticky note should land in
one glance, so the entry is exactly one line and nothing else. It writes
that line to /output/entry.txt (the file the judge reads) and also
prints it, so running it locally shows the note.
"""

import os

NOTE = "Hey you \u2014 bedhead, toothpaste chin and all, you're still my favorite view."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(NOTE + "\n")
    except OSError:
        # No writable /output (e.g. a plain local run): the printed line
        # below is still the whole entry.
        pass
    print(NOTE)


if __name__ == "__main__":
    main()
