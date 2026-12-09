"""Best Excuse Wins, variant 2.

Writes one killer excuse line for missing a deadline to /output/entry.txt.

The line is built around a single concrete household incident, told deadpan:
a cat knocks the laptop off the desk in the small hours, then claims the
warm spot the laptop used to occupy. The joke turns only in the last words,
where the cat is suddenly the one in charge, and the deadline is simply gone.

This variant is deliberately unlike variant 1, which was about a toddler
undoing an afternoon of work. Different animal, different device incident,
different voice, different turn.

The program is deterministic and uses only the Python standard library. It
writes the line, validates it against the competition gate before writing,
and exits non-zero if the line ever stops satisfying the gate.
"""

import os
import sys

# The entry: one sentence, one concrete incident, deadpan turn at the end.
MESSAGE = (
    "My cat pushed my laptop off the desk at 3 in the morning, "
    "then sat in the warm spot like a manager."
)

# The competition gate, from the kit: /output/entry.txt must be UTF-8 text
# of 1 to 140 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 140

# The task also requires a single sentence, so the line must carry exactly
# one sentence-ending full stop, at the very end.
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry line against every gate the kit enforces.

    Returns a list of problems; an empty list means the line is valid.
    """
    problems = []

    if not isinstance(text, str):
        return ["entry is not text"]

    if not text.strip():
        problems.append("entry is empty or only white space")

    length = len(text)
    if length < MIN_CHARS:
        problems.append("entry is shorter than %d character" % MIN_CHARS)
    if length > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d character cap"
            % (length, MAX_CHARS)
        )

    # Single sentence: exactly one full stop, and it must end the line.
    # Abbreviations with dots are avoided in the line itself so this count
    # is a true sentence count.
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("entry is not a single sentence ending in one full stop")

    if "?" in text or "!" in text:
        problems.append("entry carries an extra sentence-ending mark")

    # The line must be plain UTF-8 text: no control characters, no newlines.
    if any(ord(ch) < 32 for ch in text):
        problems.append("entry contains control characters")

    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")

    return problems


def write_entry(path, text):
    """Validate the line, then write it as UTF-8 text to the given path."""
    problems = validate(text)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        raise SystemExit(1)

    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    """Write the excuse line and report its length for the log."""
    write_entry(OUTPUT_PATH, MESSAGE)
    print("wrote %d characters to %s" % (len(MESSAGE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
