#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one line (<=120 chars) of advice for someone starting over,
to the hardcoded artifact path /output/entry.txt.
"""

import os

ENTRY = "Pick the smallest bill you can pay off today, pay it, and let the receipt prove you can start again."

assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, must be 1-120"
assert ENTRY.strip(), "entry must not be only whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
