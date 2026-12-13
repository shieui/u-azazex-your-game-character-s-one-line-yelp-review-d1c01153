#!/usr/bin/env python3
"""Write a one-line Yelp review from a game character rating their player."""

import os

LINE = (
    "★★☆☆☆ Your knight here: you hoarded 99 elixirs 'for the final boss,' "
    "let me die at 3 HP, then rolled credits with all 99 unused. "
    "Would not quest again."
)


def validate(line: str) -> None:
    """Fail loudly if the review would break the one-line entry rules."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} characters; limit is 199")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(expected)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected:
        raise SystemExit(
            f"verification failed: wrote {len(expected)} bytes to {path}, "
            f"read back {len(written)} differing bytes"
        )


if __name__ == "__main__":
    main()
