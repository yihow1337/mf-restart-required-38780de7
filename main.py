#!/usr/bin/env python3
"""Write this entry's one-line popup text to the competition output directory.

The gate reads entry.txt from the output directory and requires UTF-8 text of
1 to 199 characters that is not only whitespace. entry.txt beside this script
is the source of truth; FALLBACK keeps the program self-contained if it is run
on its own. Neither path depends on the clock, the environment or the working
directory, so every run writes byte-identical output.

No trailing newline is written: the artifact is exactly the 196-character line,
which stays inside the limit whether the gate counts raw bytes or strips first.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 199

# The entry: one brutally honest "Restart Required to Install Updates" popup.
FALLBACK = (
    "Restart required to install updates. "
    "The update: a rounder icon, a bug I wrote this morning. "
    "The cost: 40 unsaved tabs, the export at 94%, "
    "the one sentence that finally worked. I waited nine days."
)


def load_entry() -> str:
    """Return the popup line, preferring the entry.txt committed beside us."""
    source = Path(__file__).resolve().parent / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except OSError:
        text = FALLBACK
    # One line, no stray whitespace, whichever source supplied it.
    return " ".join(text.split())


def main() -> int:
    text = load_entry()
    if not text or len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars; the gate allows 1 to {MAX_CHARS}", file=sys.stderr)
        return 1

    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(text, encoding="utf-8")

    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
