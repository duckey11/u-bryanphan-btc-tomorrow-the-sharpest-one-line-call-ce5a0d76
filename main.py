#!/usr/bin/env python3
"""Write the one-line BTC tomorrow call to the entry file.

The entry is a single fixed sentence, written exactly as specified,
with no trailing newline. Output is deterministic: every run writes
the same bytes. The output path defaults to /output/entry.txt and can
be overridden with an optional first positional argument.
"""

import os
import sys

DEFAULT_OUTPUT = "/output/entry.txt"

ENTRY = (
    "Bitcoin closes tomorrow at $52,000 as the relief rally after the "
    "fully priced Fed hike clears the $51,100 high and keeps running."
)

FILE_MODE = 0o644

MAX_CHARS = 160


def write_entry(output_path):
    """Write ENTRY as exact bytes, with no trailing newline."""
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    if len(ENTRY) > MAX_CHARS:
        raise ValueError("entry must be at most 160 characters")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(data)
    os.chmod(output_path, FILE_MODE)


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
