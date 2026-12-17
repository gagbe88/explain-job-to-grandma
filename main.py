#!/usr/bin/env python3
"""Write this contest entry to /output/entry.txt, falling back to output/entry.txt."""

import os

ENTRY = (
    "Grandma, I am the food taster for computer programs: I try them first and "
    "write down what would have made customers sick."
)


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
