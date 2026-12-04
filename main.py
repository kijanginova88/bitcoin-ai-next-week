#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt (make.fun program/v1 harness).

Reads entry.txt next to this file and writes it to /output/entry.txt,
using only the Python standard library.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    # Enforce the same gate the sealed scorer applies: /output/entry.txt
    # must be UTF-8 text of 1 to 280 characters and not only whitespace.
    # Fail loudly here instead of writing an artifact the gate refuses.
    if not 1 <= len(text) <= 280 or not text.strip():
        raise SystemExit(
            "entry.txt fails the gate: %d characters" % len(text)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
