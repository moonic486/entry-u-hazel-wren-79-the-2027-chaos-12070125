#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open: writes one forecast line to /output/entry.txt.

The scorer gates that file as 1..140 characters of UTF-8, not only white space,
so this program holds the line to the same gate before it writes anything.
"""

import os
import tempfile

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


def write_atomic(text: str, path: str = OUT) -> None:
    """Write the text so a reader never sees a half-written entry file."""
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    handle, tmp = tempfile.mkstemp(dir=directory)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def main() -> None:
    text = gate(FORECAST)
    write_atomic(text)
    print(f"{len(text)} characters -> {OUT}")
    print(text)


if __name__ == "__main__":
    main()
