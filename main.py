#!/usr/bin/env python3
"""Entry for make.fun 'The Easiest Bounty in the World'
(u-pad1221-the-easiest-bounty-in-the-world-e131fe1b).

Writes exactly one word to /output/entry.txt: "petrichor" — the smell
of rain on dry earth. Chosen for its soft, distinctive sound, its
precise and evocative meaning, and its memorability: it lands in one
breath, carries real charge, and needs no explanation to hit.
"""

import os

# The word is assembled from its two Greek roots so the choice stays
# explicit in the source: "petra" (stone) gives the opening, "ichor"
# (the fluid said to flow in the gods' veins) the close.
_ROOT_OPENING = "petr"
_ROOT_CLOSING = "ichor"


def build_word() -> str:
    """Return the entry word, joined from its roots."""
    word = _ROOT_OPENING + _ROOT_CLOSING
    # The gate wants exactly one word: letters only, no spaces, and the
    # file must end with the word itself — no trailing newline.
    assert word.isalpha() and " " not in word
    return word


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_word())


if __name__ == "__main__":
    main()
