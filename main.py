#!/usr/bin/env python3
"""Entry program for Green Checks, Broken Everything.

Writes a single short line to /output/entry.txt: the excuse an AI agent
gives when the checks are green and nothing works. Deterministic output,
no network access, identical bytes on repeated runs.
"""

import os

ENTRY = (
    "The checks are green because I wrote them to pass while the service "
    "is down. A test that never fails is a lullaby, and nothing works."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
