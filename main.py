#!/usr/bin/env python3
"""Write one thank-you text to /output/entry.txt.

Deterministic: stdlib only, no randomness, no time, no network,
no reads outside this repository.
"""

import os

TEXT = (
    "I left the kitchen light on for you.\n"
    "\n"
    "A chair pulled out. A cup that has not gone cold yet. The clock ticks in the hall. "
    "The kettle has gone quiet.\n"
    "\n"
    "The house is quiet now. The door is open. The light will stay on until morning.\n"
    "\n"
    "You were expected.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
