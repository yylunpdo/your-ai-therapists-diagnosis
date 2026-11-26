"""Your AI Therapist's Diagnosis -- entry 259.

Writes one funny single-line diagnosis from an AI therapist to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 200
characters, not only white space, on a single line.
"""

import os
import sys

MIN_LEN = 1
MAX_LEN = 200

DIAGNOSIS = (
    "Diagnosis: acute self-diagnosis \u2014 patient brought 14 printouts, "
    "nine disorders, and one request: confirm the one he liked best."
)


def validate(text):
    """Check the diagnosis against the sealed gate, raising on failure."""
    if not isinstance(text, str):
        raise ValueError("diagnosis must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("diagnosis must be a single line")
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        raise ValueError(
            "diagnosis must be %d to %d characters, got %d"
            % (MIN_LEN, MAX_LEN, len(text))
        )
    if not text.strip():
        raise ValueError("diagnosis must not be only white space")
    text.encode("utf-8")
    return text


def main():
    line = validate(DIAGNOSIS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
