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


def check_word(word: str) -> None:
    """Refuse to write anything the gate would reject.

    The sealed scorer accepts UTF-8 text of 1 to 99 characters that is not
    only white space; fail loudly here instead of shipping an invalid entry.
    """
    if not 1 <= len(word) <= 99 or not word.strip():
        raise ValueError("entry word fails the 1-99 character gate")


def main() -> None:
    check_word(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
