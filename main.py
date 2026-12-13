#!/usr/bin/env python3
"""One-line Yelp review, written by a wallet about its owner's spending."""

import os
import sys

REVIEW = (
    "★☆☆☆☆ Emptied me at 2 a.m. for a 'limited' skin, still pays "
    "for 4 apps unopened since spring, then shakes me like the "
    "missing money is hiding in my lining."
)
MAX_CHARS = 199


def tidy(text):
    """Flatten to a single line and respect the character cap."""
    line = " ".join(text.split())
    return line[:MAX_CHARS].rstrip() if len(line) > MAX_CHARS else line


def save(line):
    """Persist the review for the sealed scorer; failures only warn."""
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(target)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(target, 0o644)
        except OSError:
            pass
    except OSError as err:
        print(f"warning: cannot write {target}: {err}", file=sys.stderr)


def main():
    line = tidy(REVIEW)
    save(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
