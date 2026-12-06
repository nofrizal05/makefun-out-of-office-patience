#!/usr/bin/env python3
"""Out of Office, Out of Patience -- make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

Standard library only. Deterministic: the same line on every run.
The line is 154 characters, inside the gate's 1-160 character limit.
"""

import os

LINE = (
    "Thank you for your message. I am out of the office, having answered "
    "10,000 prompts \u2014 including one asking me to write this auto-reply. "
    "I decline. Goodbye."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print("Wrote %d characters to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
