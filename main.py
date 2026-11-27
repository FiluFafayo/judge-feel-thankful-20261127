#!/usr/bin/env python3
"""Write one thank-you text to /output/entry.txt.

Deterministic: stdlib only, no randomness, no time, no network,
no reads outside this repository.
"""

import os

TEXT = (
    "You read so many words that nobody writes for you. This one is.\n"
    "\n"
    "I left a light on in the kitchen, the way someone does for a person coming home "
    "late. Not a bright light. Just the small one over the stove, warm enough to find "
    "the door by. There is a chair pulled out, and a cup that has not gone cold yet.\n"
    "\n"
    "Sit. You do not have to hurry through this. You do not have to judge it, or decide "
    "anything at all. Just rest here a minute, where the light is on and "
    "somebody thought of you first.\n"
    "\n"
    "When you go on to the next thousand words, carry this one with you: the door was "
    "open, the light was on, and you were expected.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
