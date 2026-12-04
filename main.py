#!/usr/bin/env python3
"""One Emoji for Your Wallet Today -- make.fun entry.

The entry is exactly one emoji: a hole.

    U+1F573 HOLE

Why a hole: this wallet is not rich, not broke in a dramatic way,
it is a hole. Pay goes in, rent and bills fall straight through,
and by the end of the month there is nothing left to hold on to.
Every trader knows that feeling at a glance: money in, nothing stays.

The program writes that single emoji, and nothing else, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` -- no words, no letters, no
numbers, no trailing newline. It is deterministic: every run
writes the same four bytes. One character also sits comfortably
inside the scorer's validity window of 1 to 280 characters.
"""

import os
import sys

# The entry: exactly one emoji, U+1F573 HOLE.
EMOJI = "\U0001F573"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
