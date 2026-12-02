#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

A brutally honest changelog line for the snooze button: versioned like a
real release note, flat and factual, with a concrete morning (6 snoozes
before 7 a.m.) and the punch saved for the end — the five-more-minutes
patch has been in production since 2019 — the fix nobody ships, because
everyone at the table has snoozed the same alarm. The program writes the
line to /output/entry.txt, the file the sealed gate reads: UTF-8, a single
line of 1 to 160 characters.
"""

import os

LINE = (
    "v2.4.1 - Fixed: alarm snoozed 6 times before 7 a.m.; known issue: "
    "the 'just five more minutes' patch has been in production since 2019."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, "entry must be one line of 1 to 160 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
