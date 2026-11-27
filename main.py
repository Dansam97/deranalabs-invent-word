"""make.fun entry — u-deranalabs-invent-a-word-we-need-17a020e0.

Coins one new English word and defines it in a single clear line.
Writes the entry text to <output dir>/entry.txt, where the output dir is
os.environ["MAKEFUN_OUTPUT_DIR"] when set, else /output.
Gate: entry.txt must be UTF-8 text of 1 to 140 characters.
"""

import os
import sys

ENTRY = "almostalgia — nostalgia for a life you never lived but very nearly did."

MAX_CHARS = 140


def validate(text: str) -> str:
    """Return text unchanged if it passes the gate, else raise ValueError."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    return text


def main() -> int:
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Round-trip check: the file on disk must be exactly the validated text,
    # so a silent encoding or newline surprise can never reach the gate.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("written file does not match the entry text")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
