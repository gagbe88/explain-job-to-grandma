#!/usr/bin/env python3
"""Write this contest entry to /output/entry.txt, falling back to output/entry.txt."""

import os

ENTRY = (
    "Grandma, I get paid to break computer programs on purpose before customers do, "
    "then I write down exactly how I broke them."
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
