#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes a single original four-line game pitch to output/entry.txt.
Fully deterministic: fixed text, no randomness, no timestamps, no network.
"""

import hashlib
import os
import sys

PITCH = (
    "Name: The Lift\n"
    "Hook: You run the elevator in a hotel that grows a new floor every night, "
    "and every floor wants something different from you.\n"
    "Core loop: In the first 30 seconds you pick up a guest, ride to a random "
    "floor, and finish its 20-second micro-job \u2014 deliver a parcel, dodge a "
    "ghost, or catch a falling piano \u2014 before the doors close.\n"
    "Why replay: Each run deals ten floors from a deck of forty, with three "
    "upgrade choices between floors and a building mood that changes the speed, "
    "lighting, and hazards, so no two shifts ever play the same.\n"
)


def main() -> int:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    digest = hashlib.sha256(PITCH.encode("utf-8")).hexdigest()
    print(f"wrote {out_path} ({len(PITCH)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
