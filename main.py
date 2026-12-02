#!/usr/bin/env python3
"""Placard from 3026 - make.fun entry.

Writes the one-line placard for a future archaeologist to
/output/entry.txt (UTF-8).

The entry: This rectangle was our god, our map, our camera and our
argument machine — we carried it everywhere and still asked strangers
for directions.
"""

import sys
from pathlib import Path

ENTRY = "This rectangle was our god, our map, our camera and our argument machine — we carried it everywhere and still asked strangers for directions."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def validate_entry(text):
    """Competition gate: the entry must be 1-280 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # A placard is one complete sentence that explains the object.
    if not text.endswith("."):
        raise ValueError("placard must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("placard must be at least 5 words")
    # The placard only works if it names the object it explains.
    if "rectangle" not in text:
        raise ValueError("placard must mention the rectangle")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
