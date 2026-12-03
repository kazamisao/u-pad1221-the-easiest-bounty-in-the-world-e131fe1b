#!/usr/bin/env python3
"""Entry for make.fun 'The Easiest Bounty in the World'
(u-pad1221-the-easiest-bounty-in-the-world-e131fe1b).

Writes exactly one word to /output/entry.txt: "petrichor" — the smell
of rain on dry earth. Chosen for its soft, distinctive sound, its
precise and evocative meaning, and its memorability: it lands in one
breath, carries real charge, and needs no explanation to hit.
"""

import os

WORD = "petrichor"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
