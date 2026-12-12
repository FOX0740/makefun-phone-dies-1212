#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one original funny line about a phone dying at 1% battery
to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    'My phone hit 1%, whispered "tell the charger I loved it," '
    "and died before I could say it back."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)
    # Verify: re-read the file and confirm it is byte-identical to the
    # entry and inside the competition gate (1-140 characters, not only
    # whitespace).
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == ENTRY.encode("utf-8"), "entry.txt is not byte-identical to the entry"
    text = raw.decode("utf-8")
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140 gate"
    assert text.strip(), "entry is only whitespace"
    print(f"Verified: {len(text)} chars, byte-identical, within gate.")


if __name__ == "__main__":
    main()
