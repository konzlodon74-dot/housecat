"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one gloriously insincere housecat apology (1-200 chars) to
/output/entry.txt as UTF-8 with no trailing newline.
"""

import os
import sys

APOLOGY = (
    "I am deeply sorry you witnessed me knock the vase off the table; "
    "in my defense, it was standing there like it owned the place, "
    "which is my job."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = APOLOGY.strip()
    if "\n" in text or "\r" in text:
        print("error: apology must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"error: length {len(text)} outside 1-200", file=sys.stderr)
        return 1
    if text != APOLOGY:
        print("error: apology has leading/trailing whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"{len(text)} characters written to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
