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


def validate_joke(text: str) -> None:
    """Raise ValueError unless text is a clean one-line excuse."""
    if not isinstance(text, str):
        raise ValueError("joke must be a string")
    if not text or text.strip() == "":
        raise ValueError("joke must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if len(text) > 140:
        raise ValueError(f"joke too long: {len(text)} characters (max 140)")
    if text != text.strip():
        raise ValueError("joke must not have leading or trailing whitespace")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError(f"joke contains a control character: U+{ord(ch):04X}")


def main() -> None:
    validate_joke(JOKE)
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
