#!/usr/bin/env python3
"""Hand the bundled cat picture to the grader, byte for byte.

The entry is a single artifact, ``entry.png``: a 1024x1024 picture of a
tiny ginger kitten mid-yawn, wedged into a cardboard box slightly too
small for it. The grader runs this program twice in a network-free
sandbox and wants identical output both times, so there is nothing
clever here: the bytes shipped next to this file are streamed out to
the output directory and the copy is checked by comparing the bytes
themselves. Python 3.13, standard library only.
"""

import os
import sys

ARTIFACT = "entry.png"
FALLBACK_DIR = "/output"
SLICE = 64 * 1024


def here():
    """Directory this program lives in."""
    return os.path.dirname(os.path.realpath(__file__))


def out_folder():
    """Where the grader wants the artifact, env override or default."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return wanted if wanted else FALLBACK_DIR


def stream_bytes(origin, goal):
    """Copy origin to goal in slices; return how many bytes moved."""
    moved = 0
    with open(origin, "rb") as reader, open(goal, "wb") as writer:
        while True:
            piece = reader.read(SLICE)
            if not piece:
                break
            writer.write(piece)
            moved += len(piece)
    return moved


def main():
    origin = os.path.join(here(), ARTIFACT)
    if not os.path.isfile(origin):
        print("error: bundled entry.png not found", file=sys.stderr)
        return 1
    folder = out_folder()
    os.makedirs(folder, exist_ok=True)
    goal = os.path.join(folder, ARTIFACT)
    stream_bytes(origin, goal)
    with open(origin, "rb") as first, open(goal, "rb") as second:
        if first.read() != second.read():
            print("error: entry.png copy does not match the original",
                  file=sys.stderr)
            return 1
    print("wrote", goal)
    return 0


if __name__ == "__main__":
    sys.exit(main())
