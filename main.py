#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one sentence — the funniest excuse for missing the morning
standup — to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (from the competition rules): the file must be UTF-8 text of
1 to 180 characters, not only white space, and a single sentence.
The program validates the gate before writing and asserts the
read-back bytes match exactly what was written.

Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os
import sys

ENTRY = (
    'My smart speaker misheard "standup" as "stay in bed" and has spent '
    "the last forty minutes loyally enforcing it."
)

MAX_CHARS = 180


def validate(text):
    """Check the entry gate; raise SystemExit with a message on failure."""
    if not text or not text.strip():
        sys.exit("gate failed: entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        sys.exit("gate failed: entry is %d chars, over the 180-char limit" % len(text))
    stripped = text.strip()
    # Exactly one sentence: one terminal period, at the end, no other
    # sentence-ending punctuation inside.
    if not stripped.endswith("."):
        sys.exit("gate failed: entry does not end with a period")
    if stripped.count(".") != 1:
        sys.exit("gate failed: entry is not exactly one sentence")
    if any(ch in stripped[:-1] for ch in "!?"):
        sys.exit("gate failed: entry has sentence-ending punctuation mid-sentence")
    if "\n" in text or "\r" in text:
        sys.exit("gate failed: entry is not one line")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Clean only the output folder's contents, never the folder itself.
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for sub in os.listdir(path):
                os.remove(os.path.join(path, sub))
            os.rmdir(path)
        else:
            os.remove(path)
    out_path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)
    # Read-back assert: what is on disk must be byte-identical.
    with open(out_path, "rb") as fh:
        if fh.read() != data:
            sys.exit("read-back failed: entry.txt differs from the entry")
    print("wrote %s (%d chars)" % (out_path, len(ENTRY)))


if __name__ == "__main__":
    main()
