# SPDX-License-Identifier: MIT
"""One word for your Wi-Fi speed right now, plus a punchy note.

Deterministic, stdlib-only. Writes the entry text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

# One word, then a note of six words (limit: eight words / 100 chars;
# whole text limit: 180 chars).
WORD = "Tectonic"
NOTE = "Continental drift just lapped my download."
ENTRY = WORD + ". " + NOTE  # e.g. "Tectonic. Continental drift ..."


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
