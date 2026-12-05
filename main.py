#!/usr/bin/env python3
"""Writes one poem about the last message never sent to entry.txt."""

import os

SCENE = (
    "We kept your phone charged for a year,",
    "on the kitchen counter, beside the fruit.",
    "Texts arrived from people who didn't know.",
    "We read them aloud to no one.",
)
THE_MESSAGE = (
    "The last message I ever wrote you",
    "sits in the sent folder of that phone:",
    '"the plums are ripe. come and get them."',
)
CLOSING_WORD = "Delivered."

POEM = "\n".join(SCENE + THE_MESSAGE + (CLOSING_WORD,)) + "\n"


def main():
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert 1 <= len(POEM) <= 1000, "poem outside the 1-1000 character gate"
    assert POEM.strip(), "poem is only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
