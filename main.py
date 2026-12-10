#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon, reviewing Earth after
four billion years of watching it. Deterministic: the line is hardcoded,
no randomness, no network, no clock reads.
"""

import os

LINE = (
    "Four billion years pulling your tides, and all I get is a flag, "
    "a footprint, and a species that stares back and calls it romance."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Create /output if it is missing; never remove the directory itself,
    # the grader mounts it as a volume.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear previous contents one entry at a time.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for sub in os.listdir(path):
                os.remove(os.path.join(path, sub))
            os.rmdir(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
