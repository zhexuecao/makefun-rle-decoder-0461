"""Decode one run-length encoded line as fast as plain Python allows.

Reads the single /input/<id>.in file and writes /output/<id>.out.
Letters and counts are split apart with bytes.translate (C speed),
so no regular expression module is loaded and no per-character
Python loop runs over the line.
"""

import os

# Delete every digit and the trailing newline, leaving the letters.
_DELETE_DIGITS = b"0123456789\n"
# Turn every letter into a space, leaving the counts to split.
_LETTER_TO_SPACE = bytes.maketrans(
    b"abcdefghijklmnopqrstuvwxyz", b" " * 26
)
_SINGLE = [bytes([i]) for i in range(128)]


def main() -> None:
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    letters = data.translate(None, _DELETE_DIGITS)
    counts = map(int, data.translate(_LETTER_TO_SPACE).split())
    decoded = b"".join(
        _SINGLE[letter] * count for letter, count in zip(letters, counts)
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "wb") as f:
        f.write(decoded)
        f.write(b"\n")


if __name__ == "__main__":
    main()
