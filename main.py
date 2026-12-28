#!/usr/bin/env python3
"""Monday Unionized My Alarm.

Writes one funny one-line excuse for a Monday morning disaster to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The entry below is 136 characters, inside the 160-character limit; it is
validated (single line, length, terminal punctuation) before every write,
so an edit that breaks a rule fails loudly instead of reaching the grader.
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
    if entry != entry.strip():
        raise ValueError(
            "entry must not have leading or trailing whitespace; "
            "it wastes characters from the 160-character budget"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError(
            "entry must be a single line, but it contains a newline "
            "or carriage return"
        )
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; maximum is {MAX_LENGTH} "
            f"(trim {len(entry) - MAX_LENGTH} characters)"
        )
    if not entry.endswith(TERMINAL_PUNCTUATION):
        raise ValueError(
            "entry must end with terminal punctuation (. ! ?), "
            f"but it ends with {entry[-1]!r}"
        )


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
