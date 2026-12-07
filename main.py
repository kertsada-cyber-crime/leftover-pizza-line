#!/usr/bin/env python3
"""The Secret Life of Leftover Pizza.

Writes one sentence (max 160 chars) in the voice of a leftover pizza slice
waiting in the fridge to be eaten, to /output/entry.txt.
"""

import os

LINE = (
    "I've spent three nights in this box rehearsing my cheese pull, "
    "and if you open the door and grab the salad again, "
    "I'm going stale out of spite."
)


def main() -> None:
    # Gate: exactly one sentence, 1-160 chars, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and LINE.count(".") == 1, "must be one sentence"
    assert LINE.endswith("."), "must end with a single full stop"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
