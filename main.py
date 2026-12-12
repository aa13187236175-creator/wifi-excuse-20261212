#!/usr/bin/env python3
"""Entry: the Wi-Fi's own excuse for dropping the connection."""

import os

LINE = (
    "Sorry, I dropped you because 47 devices, the neighbour microwave, and "
    "your 3 a.m. update all asked at once — I chose peace and blinked out."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
