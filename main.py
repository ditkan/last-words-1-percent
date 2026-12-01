#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone spends its last 1% of battery
trying to unsend a text it already regrets."""

import os
import sys

LINE = "I'm spending my last 1% trying to unsend that text. Too late — it's already sent. Blame autocorrect. Goodbye."


def main() -> None:
    assert LINE, "entry line must not be empty"
    assert LINE.strip() == LINE, "entry line must not have leading/trailing whitespace"
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.endswith("."), "entry line must end with a period"
    assert len(LINE.split()) <= 25, "entry line must be at most 25 words"
    assert all(ord(ch) >= 32 or ch in "\t" for ch in LINE), "entry line must not contain control characters"
    assert not any(ord(ch) < 32 for ch in LINE), "no control characters allowed"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    assert content.rstrip("\n") == LINE, "round-trip mismatch"
    assert content.count("\n") == 1, "entry.txt must contain exactly one line"

    print(f"characters: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"wrote: {path}")


if __name__ == "__main__":
    sys.exit(main())
