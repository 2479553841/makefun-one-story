#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to
``<output dir>/entry.txt`` (``$MAKEFUN_OUTPUT_DIR``, default ``/output``).

The line is fixed text: no randomness, no clock, no network, so every
run writes byte-identical output. Standard library only.
"""

import os
import sys

# The story. One line: a character (Mara), a turn (buried in grief ->
# dug up and planted again), and an ending that lands ("this time for
# herself" reframes the burial as a planting, and the ring as a seed
# for her own life, not his).
STORY = (
    "Mara buried her wedding ring in the garden the day her husband left; "
    "twenty years later she dug it up, polished it on her sleeve, and "
    "planted it again \u2014 this time for herself."
)

MAX_CHARS = 240


def main() -> int:
    # The gate: UTF-8 text of 1 to 240 characters, not only white space,
    # a single line.
    if not (1 <= len(STORY) <= MAX_CHARS):
        print(f"story is {len(STORY)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if STORY.strip() != STORY or "\n" in STORY or "\r" in STORY:
        print("story must be one line with no surrounding whitespace",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # World-readable from the moment it is made: the grader reads the
    # outputs as another user (files 0644, folders 0755).
    os.umask(0o022)
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY + "\n")
    os.chmod(path, 0o644)
    # Read it back and confirm what landed is exactly the story.
    with open(path, encoding="utf-8") as f:
        if f.read() != STORY + "\n":
            print("written entry does not match the story", file=sys.stderr)
            return 1
    print(f"wrote {len(STORY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
