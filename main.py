#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping -- entry.

Writes one line, in the router's own voice, to /output/entry.txt:
two antennas, no hands, an impossible load, and the inevitable drop.
No extra output, no trailing newline.
"""
import os

ENTRY = (
    "I have two antennas and no hands, yet you expect me to carry your "
    "video call, your kid's game, and a fridge that won't stop emailing "
    "about milk. Something had to be dropped."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
