#!/usr/bin/env python3
"""One Packet, One Genius Upgrade entry for make.fun.

Writes the entry line to /output/entry.txt.
"""

import os

ENTRY = "Whisk white miso into foaming brown butter and toss it through the drained noodles: nutty, caramelised, deeply savoury — the packet tastes like a chef's late-night bowl."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
