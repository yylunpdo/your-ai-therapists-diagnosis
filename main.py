"""Your AI Therapist's Diagnosis -- entry 259.

The program writes one funny single-line diagnosis from an AI
therapist to /output/entry.txt. The sealed gate requires UTF-8 text
of 1 to 200 characters, not only white space, on a single line.

The line is fixed text: the joke is the diagnosis itself, so the
program's job is to guard the gate and emit it byte for byte.
"""

import os
import sys

# Sealed gate for /output/entry.txt (competition rules, "The gate").
MIN_LEN = 1
MAX_LEN = 200
OUTPUT_NAME = "entry.txt"

# The diagnosis. Deadpan clinical voice, the turn lands at the end:
# the patient did the diagnosing and only wants a rubber stamp.
DIAGNOSIS = (
    "Diagnosis: acute self-diagnosis \u2014 patient brought 14 printouts, "
    "nine disorders, and one request: confirm the one he liked best."
)


def build_diagnosis():
    """Return the single-line diagnosis exactly as it will be judged."""
    return DIAGNOSIS


def validate_line(text):
    """Check one line against the gate; raise ValueError on failure.

    Checks, in order: it is text, it is a single line, its length is
    inside [MIN_LEN, MAX_LEN], it is not only white space, and it
    encodes as UTF-8.
    """
    if not isinstance(text, str):
        raise ValueError("diagnosis must be text, got %s" % type(text).__name__)
    if "\n" in text or "\r" in text:
        raise ValueError("diagnosis must be a single line")
    size = len(text)
    if size < MIN_LEN or size > MAX_LEN:
        raise ValueError(
            "diagnosis must be %d to %d characters, got %d"
            % (MIN_LEN, MAX_LEN, size)
        )
    if not text.strip():
        raise ValueError("diagnosis must not be only white space")
    text.encode("utf-8")
    return text


def output_path():
    """Resolve the output directory (grader sets MAKEFUN_OUTPUT_DIR)."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), OUTPUT_NAME)


def write_entry(text):
    """Validate the line, then write it plus one trailing newline."""
    line = validate_line(text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main():
    write_entry(build_diagnosis())
    return 0


if __name__ == "__main__":
    sys.exit(main())
