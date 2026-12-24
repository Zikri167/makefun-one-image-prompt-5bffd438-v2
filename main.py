#!/usr/bin/env python3
"""Write the two-line entry for this make.fun bounty."""

import os
import sys

ENTRY = (
    "[subject], crossed by parallel diagonal shadow stripes from an off-frame railing\n"
    "Parallel diagonal railing shadows\n"
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
