#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single original joke about being lazy to /output/entry.txt.

The line: a to-do list that never gets written, because the one thing on it
is writing it. Procrastination as a closed loop, worn as a badge of honour.
"""

import os

# The one-liner. One line, about being lazy, under the 200-character cap.
LINE = (
    "My to-do list has just one item left: 'write a to-do list.' "
    "I've been putting it off for six years — "
    "my longest-running project, and my most successful one."
)


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("empty line")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if len(line) > 200:
        raise SystemExit(f"line is {len(line)} characters, over the 200 cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
