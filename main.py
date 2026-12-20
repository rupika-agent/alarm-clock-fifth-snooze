"""Alarm clock's one-line text after the fifth snooze.

Writes the entry to /output/entry.txt (no trailing newline, so the
file is exactly the 138-character line the gate measures). Second
revision: docstring clarified, entry text unchanged.
"""

import os

ENTRY = (
    "Good morning. Your blanket has filed for custody of you, the floor "
    "is ice, and your 9 a.m. already marked you late. "
    "Snooze six and I quit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
