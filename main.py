#!/usr/bin/env python3
"""Monday Unionized My Alarm.

Writes one funny one-line excuse for a Monday morning disaster to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).
"""

import os
import sys

ENTRY = (
    "Running late: my alarm saw it was Monday and quietly unionized, "
    "my keys are in yesterday's jeans, and yesterday's jeans are in the wash."
)

MAX_LENGTH = 160
TERMINAL_PUNCTUATION = (".", "!", "?")


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* is a single punctuated line."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; maximum is {MAX_LENGTH}"
        )
    if not entry.endswith(TERMINAL_PUNCTUATION):
        raise ValueError("entry must end with terminal punctuation (. ! ?)")


def main() -> int:
    validate(ENTRY)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # Write exactly the entry text, with no trailing newline.
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # The grader requires a world-readable entry file; set it explicitly
    # rather than relying on the process umask.
    os.chmod(output_path, 0o644)

    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
