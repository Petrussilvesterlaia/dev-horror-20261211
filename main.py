#!/usr/bin/env python3
"""Write a one-sentence developer horror story to /output/entry.txt."""

import os
import sys

ENTRY = (
    "The pager woke me at 3:07 in the morning for a production deploy I "
    "never made, and the audit log showed my own account approving it "
    "\u2014 timestamped twelve minutes from now."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 200
TERMINATORS = ".!?"


def validate(text):
    """Raise ValueError unless text is one clean sentence within the limit."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters; the limit is %d" % (len(text), MAX_LENGTH)
        )
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry contains a control character: %r" % char)
    if text[-1] not in TERMINATORS:
        raise ValueError("entry must end with a sentence terminator")
    # Exactly one terminator, and it must be the final character.  Internal
    # abbreviations would break the one-sentence rule, so reject them too.
    terminator_count = sum(1 for char in text if char in TERMINATORS)
    if terminator_count != 1:
        raise ValueError(
            "entry must contain exactly one sentence terminator; found %d"
            % terminator_count
        )
    return text


def main():
    validate(ENTRY)
    parent = os.path.dirname(OUTPUT_PATH)
    os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
