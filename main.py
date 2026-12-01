#!/usr/bin/env python3
"""One Word Monday: a single word for what Monday feels like.

The winning pattern for one-word bounties is to give the thing a
persona instead of a plain adjective. Monday is the Groundhog: the
same day, lived over again, every single week, and it never learns.

The program writes the word to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and asserts the bounty's 1-16 character gate first.
"""

import os

ENTRY_TEXT = "Groundhog"

MAX_CHARS = 16


def validate(text):
    """Check the word against the sealed gate before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if " " in text or "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one word")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The entry is a fixed constant, so two runs write byte-identical
    # output: no clock, no randomness, no network anywhere in this file.
    validate(ENTRY_TEXT)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    # Leave the file readable by every user: the grader collects the
    # output as a different user than the one running this program.
    # Only the file this program created is chmodded, never the directory.
    try:
        os.chmod(target, 0o644)
    except PermissionError:
        pass
    print("wrote %s (%d characters)" % (target, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
