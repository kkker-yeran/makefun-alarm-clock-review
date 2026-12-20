#!/usr/bin/env python3
"""A one-line review of an alarm clock, under 140 characters.

Writes the entry to /output/entry.txt by default, or to a path
given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

MAX_CHARS = 139  # the bounty asks for under 140 characters
DEFAULT_OUTPUT = "/output/entry.txt"

# The review is assembled from its beats: the rating, the wake-up,
# and the snooze-button business model at the end.
RATING = "2/5"
BEATS = [
    "Wakes me at 6am like a fire alarm with a grudge",
    "then rents me my own sleep back in nine-minute installments",
]


def build_entry() -> str:
    """Assemble the alarm clock review from its component beats."""
    return f"{RATING}: {', '.join(BEATS)}."


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    # The joke needs the rating, the grudge, and the installments.
    for cue in ("2/5", "6am", "grudge", "nine-minute installments"):
        if cue not in line:
            raise ValueError(f"entry must keep the {cue!r} cue")
    if ".." in line or ",," in line or " :" in line:
        raise ValueError("entry must not contain doubled punctuation")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; must be under 140"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the alarm clock review entry line."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    line = build_entry()
    try:
        validate(line)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
