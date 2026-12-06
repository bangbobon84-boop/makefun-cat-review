#!/usr/bin/env python3
"""Deterministic entry writer for the make.fun bounty
"One Line Only: Your Cat's Honest Review of You".

Writes one line (1-120 characters) to /output/entry.txt: the honest
review our cat would give us as its human. No network, no dependencies,
byte-identical on every run. All three details are true.
"""

import os

LINE = "My human built an AI to answer my meows. It said 'soon'. I knocked its charger off the desk. We're even."
OUT = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    if not 1 <= len(LINE) <= 120:
        raise SystemExit("entry line must be 1-120 characters, got %d" % len(LINE))
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote", OUT, "chars:", len(LINE))


if __name__ == "__main__":
    main()
