#!/usr/bin/env python3
"""Write one funny one-line excuse for forgetting a birthday.

The excuse is a single fixed line: a well-meant memory trick (using the
birthday as a phone PIN) that backfires on the day itself, ending with a
stranger at the repair shop delivering the greeting first.
"""

import os
import shutil

ENTRY = (
    "I made your birthday my phone PIN so I could never forget it, "
    "then fat-fingered it three times on the day, and the guy at the "
    "repair shop unlocked it and wished you happy birthday first."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def clean_output_contents(directory):
    """Remove only the contents of the output folder, never the folder."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clean_output_contents(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
