#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one sharp line about what AI does to the job of building software
by 2027 to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "By 2027, the only human left in code review is the one the model "
    "blames in the postmortem for the bug it shipped at 3 a.m."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
