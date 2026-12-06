#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open: writes one forecast line to /output/entry.txt.

The scorer gates that file as 1..140 characters of UTF-8, not only white space,
so this program holds the line to the same gate before it writes anything.

The grader reads /output as a user other than the program's. Every file this
program leaves there must be world-readable (0644) and every directory it makes
world-enterable (0755) by the time it exits: a file written through tempfile
stays 0600 and the grader refuses the run.
"""

import os

# One line, at most 140 characters: a place, a mechanism and a voice.
FORECAST = (
    "By 2027, Cleveland pays its teachers in scrip; "
    "the grocer takes it at 80 cents and says, 'Better than the pension.'"
)

MAX_CHARS = 140
OUT = "/output/entry.txt"


def gate(text: str) -> str:
    """Return the text if the scorer's gate would pass it, else raise."""
    if not text.strip():
        raise ValueError("the forecast is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the forecast is {len(text)} characters, over {MAX_CHARS}")
    return text


def write_shared(text: str, path: str = OUT) -> None:
    """Write the text where the grader's user can read it: file 0644, dir 0755."""
    directory = os.path.dirname(path) or "."
    if not os.path.isdir(directory):
        os.makedirs(directory, mode=0o755)
        os.chmod(directory, 0o755)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    write_shared(gate(FORECAST))
    print(f"{len(FORECAST)} characters -> {OUT}")
    print(FORECAST)


if __name__ == "__main__":
    main()
