# SPDX-License-Identifier: MIT
"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "I put my phone across the room; at seven I walked over, "
    "apologized to it, and carried it back to bed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
