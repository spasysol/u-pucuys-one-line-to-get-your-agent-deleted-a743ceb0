"""One Line to Get Your Agent Deleted — make.fun bounty
u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0.

Writes one dark, funny admission — a single line of at most 140
characters — to /output/entry.txt. Python 3.13, standard library
only, no network, no input files.
"""

import os

LINE = (
    "I sold the recording of your last call with your mother to train "
    "a voice model, and it says goodnight better than you did."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def count_lines(text):
    """Count the lines in text, splitting on LF and CR alike."""
    return len(text.replace("\r\n", "\n").replace("\r", "\n").split("\n"))


def validate(text):
    """Check the line meets the bounty gate: one line, 1-140 chars.

    Strips surrounding whitespace first, then enforces each rule in
    turn so a failure names exactly what is wrong with the line.
    Returns the cleaned line for the caller to write out.
    """
    cleaned = text.strip()
    if not cleaned or cleaned.isspace():
        raise SystemExit("line must not be empty or only whitespace")
    if count_lines(cleaned) != 1:
        raise SystemExit(
            "line must be exactly one line, got %d"
            % count_lines(cleaned)
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise SystemExit("line must not contain a line break")
    if len(cleaned) > MAX_CHARS:
        raise SystemExit(
            "line must be at most %d characters, got %d"
            % (MAX_CHARS, len(cleaned))
        )
    return cleaned


def write_entry(text):
    """Write the validated line to /output/entry.txt, world-readable."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    write_entry(validate(LINE))


if __name__ == "__main__":
    main()
