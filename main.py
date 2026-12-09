#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late - one sentence,
under 140 characters - to /output/entry.txt.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my neighbour's parrot learned my doorbell, "
    "rang it 40 times, and I spent an hour apologising to a very "
    "confused postman."
)


def main() -> None:
    # Gate: one sentence, 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip() == LINE and LINE.count(".") == 1, "one sentence only"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
