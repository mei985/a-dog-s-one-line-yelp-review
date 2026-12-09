#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Deterministic: no network, no input, no randomness. Writes the single
entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and prints it.
"""

import os

ENTRY = (
    "\u2605\u2605\u2605\u2605\u2606 The vacuum is loud, rude, and eats my crumbs "
    "\u2014 but the couch smells incredible and the snacks underneath are "
    "elite. Staying. Would bark again."
)


def build_entry():
    """Return the single entry line."""
    return ENTRY


def validate_entry(entry):
    """Hard gate: the entry must be 1-200 characters."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(entry)
        )
    return entry


def main():
    entry = validate_entry(build_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
