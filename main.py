#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one sentence, in the voice of a git commit message, explaining why
production broke on Monday morning, to /output/entry.txt.
"""

import os

ENTRY = (
    "fix: prod died at 06:12 because my Friday 'quick config tweak' "
    "deleted 14,203 sessions and emailed the CEO the success report"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
