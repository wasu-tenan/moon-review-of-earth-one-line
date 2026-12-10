#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line -- the Moon's review of Earth after watching it
for four billion years -- to ``entry.txt`` inside the output directory.

Output directory: ``$MAKEFUN_OUTPUT_DIR`` if set, else the ``--output``
argument if given, else ``/output``.  The file holds exactly the line
(no trailing newline), so its character count is the line's length.

Stdlib only. Deterministic: the same line every run. No network.
"""

import os
import sys

LINE = (
    "Four billion years, one job: dragging your oceans twice a day "
    "while 8 billion of you stare back, lights on, and still call it romance."
)


def resolve_output_dir(argv):
    """Return the directory entry.txt goes in, honouring --output."""
    for i, arg in enumerate(argv):
        if arg == "--output" and i + 1 < len(argv):
            value = argv[i + 1]
            return value if value.endswith(".txt") else value
        if arg.startswith("--output="):
            value = arg.split("=", 1)[1]
            return value if value.endswith(".txt") else value
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main(argv):
    target = resolve_output_dir(argv)
    if target.endswith(".txt"):
        path = target
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(target, exist_ok=True)
        path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
