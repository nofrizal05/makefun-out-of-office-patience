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


def _validate(line: str) -> str:
    """Return the entry line, raising loudly if it breaks the gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1-160
    characters, not only whitespace, and a single line. Strip trailing
    whitespace so a stray space can never silently break the count.
    """
    text = line.rstrip()
    if not text:
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    return text


def main() -> None:
    text = _validate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print("Wrote %d characters to %s" % (len(text), path))


if __name__ == "__main__":
    main()
