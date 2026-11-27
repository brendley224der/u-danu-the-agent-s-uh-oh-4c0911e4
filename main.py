#!/usr/bin/env python3
"""The Agent's Uh-Oh -- make.fun entry.

One word an agent blurts out when it has no idea what to do: 404.

The word is the joke itself. An agent that is completely lost does not
reach for poetry -- it reaches for the only status it knows: not found.
Short, machine-native, instantly understood, and repeatable out loud.

Pure standard library, deterministic, no network, no input, no secrets.
Writes exactly the word (no trailing newline) to /output/entry.txt.
"""

import os

WORD = "404"
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
