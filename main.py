#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to <output>/entry.txt: a single line,
90 characters, plain UTF-8. Deterministic by construction: no input, no
network, no randomness, no clock — the same bytes on every run.
"""

import os
import sys

JOKE = (
    "I trained an AI on my dating history and it filed a restraining "
    "order against my own type."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must hold exactly the one line, and a
    # newline would add a byte the one-line contract does not ask for.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
