#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line -- make.fun entry.

Writes one funny, realistic prediction about ordinary life in 2030
to /output/entry.txt, the artifact the program/v1 harness gates
(1-160 characters, one line) and the house judge compares.
The line is fixed and hand-written, so every run writes the same
bytes. Standard library only, no network, no environment reads,
and no dependence on the working directory: the only absolute
path is /output, the harness output mount.
"""

import os
from pathlib import Path

# Revised line: the fridge draft was warm but the obvious 2030
# gag. An AI assistant that can decline meetings is already
# arriving, so the sting is believable: the tool meant to give
# the calendar back invents a new meeting to justify itself.
# The 30-minute detail makes it read like a real invite.
LINE = (
    "In 2030, my AI assistant will decline pointless meetings "
    "for me, then book a 30-minute meeting to explain why."
)

MAX_CHARS = 160


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    # The gate caps the file at 160 characters; leave room for the
    # trailing newline so the file itself stays inside the cap.
    if len(text) + 1 > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
