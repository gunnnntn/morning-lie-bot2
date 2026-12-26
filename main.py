#!/usr/bin/env python3
"""Write the one-sentence entry for the morning-lie bounty.

Stdlib only. Writes to /output/entry.txt, falling back to
$MAKEFUN_OUTPUT_DIR/entry.txt, then ./entry.txt.
"""

import os

ENTRY = (
    "I'll buy milk on the way home, I say to my black coffee, "
    "putting the empty carton back in the fridge like it might "
    "refill itself by tonight."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def validate(text):
    """Gate mirror: 1-240 chars, non-blank, exactly one sentence."""
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate is 1-240"
    assert text.strip(), "entry is blank"
    endings = [c for c in text if c in ".!?"]
    assert len(endings) == 1 and text.endswith(endings[0]), (
        "entry must be a single sentence ending in one terminator"
    )


def main():
    validate(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
