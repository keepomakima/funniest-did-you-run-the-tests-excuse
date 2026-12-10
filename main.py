#!/usr/bin/env python3
"""Write one 'Did you run the tests?' excuse to entry.txt.

Stdlib only, no network. Writes to $MAKEFUN_OUTPUT_DIR/entry.txt when
set, otherwise /output/entry.txt.
"""

import os

JOKE = (
    "I optimized the test suite for speed. "
    "It now runs in zero seconds and tests nothing. Ship it."
)


def main() -> None:
    # Gate: the excuse must be one line of 1-140 characters.
    if not 1 <= len(JOKE) <= 140 or not JOKE.strip():
        raise ValueError(
            f"JOKE fails the entry gate: {len(JOKE)} characters, "
            "expected 1-140 characters"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.replace(tmp, path)
    # Verify the committed file is byte-identical to the joke.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != JOKE:
            raise RuntimeError("entry.txt verification failed")


if __name__ == "__main__":
    main()
