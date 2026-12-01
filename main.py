#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun program/v1 entry.

Writes one line (at most 160 characters) to /output/entry.txt:
a single line roasting tech or AI.
"""

import os

LINE = "Your code has more red flags than a dating profile written in Comic Sans — and it still swiped right on production."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
