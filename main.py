#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

Reasoning: the mug texts like a neglected partner, not a prop. It
opens with the time stamp of the brief, reintroduces itself ("It's
me, your mug") as if forgotten, and the identity crisis -- starting
to identify as a pen holder, the fate of every abandoned desk mug --
is the specific joke. Ending on the one-word plea "Refill?" keeps it
a text message, not a monologue. 92 characters, under the 160 limit.
"""
import os

# Structure: timestamp, reintroduction, identity crisis, one-word plea.
LINE = (
    "3 PM. It's me, your mug. Empty since noon, I'm starting to "
    "identify as a pen holder. Refill?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
