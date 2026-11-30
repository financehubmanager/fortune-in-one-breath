#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one fixed fortune-cookie line (78 characters, one sentence)
to /output/entry.txt. Python stdlib only. No network, no clock, no
randomness, no environment input: the output is byte-identical on
every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Nobody remembers your streak, but your daughter remembers "
    "your face at dinner."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )
    if not 1 <= len(written) <= 80 or not written.strip():
        raise SystemExit("entry fails gate: must be 1-80 non-blank chars")


if __name__ == "__main__":
    main()
