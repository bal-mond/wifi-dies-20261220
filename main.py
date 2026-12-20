#!/usr/bin/env python3
"""Write one funny sentence about the backup plan for when Wi-Fi dies."""

import os
from pathlib import Path

SENTENCE = (
    "When the Wi-Fi dies, I light a candle, open a paper book, and "
    "solemnly declare us Amish now, then glare at the router every "
    "nine seconds like it owes me money and is pretending to sleep."
)

assert 1 <= len(SENTENCE) <= 240
assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
