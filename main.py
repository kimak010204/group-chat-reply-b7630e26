#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument.

The idea is simple: nobody wants to be the next person to type if
typing means hosting the family gathering, cooking for everyone,
and then explaining the whole thread to Mom face to face. The
threat is funny because it is wildly out of proportion, and it
works because every person in the chat can picture it instantly.

This program writes that reply as a single line of text to a file
named entry.txt inside the directory named by the environment
variable MAKEFUN_OUTPUT_DIR. If the variable is unset, the file
goes to /output/entry.txt, which is where the grading sandbox
looks for it. The output directory is created when needed.

There is no randomness, no clock reading, and no network access,
so repeated runs always produce exactly the same bytes. The
program never writes anything into its own repository folder.
"""

import os
from pathlib import Path

# The entry: 89 characters, one line, well inside the gate.
ENTRY = (
    "New rule: whoever types next has to host, cook, and explain "
    "this thread to Mom in person."
)


def target_file() -> Path:
    """Resolve the entry.txt path for the current environment."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(chosen) if chosen else Path("/output")
    return base / "entry.txt"


def main() -> None:
    """Create the output folder if needed and write the line."""
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 280
    destination = target_file()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Explicit bytes keep the file identical on every platform.
    destination.write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
