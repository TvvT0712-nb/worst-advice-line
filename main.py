"""Worst-advice entry: write the single judged line to the grader output.

The entry is deliberately self-contained: no dependencies, no network, no
environment-controlled paths. The output location is fixed to
``/output/entry.txt`` so nothing outside this file can redirect the write.
"""

import os

# Winner (round 27, preserved verbatim): canonical advice literalised into a
# gift total-cost lock-in -- the free acquisition becomes a recurring
# $300/month bill, and the punch word "hay" lands last. 95/140 chars.
# Kept as one literal so the judged text is auditable at a glance.
LINE = "Grandpa said never look a gift horse in the mouth; the free horse now eats $300 a month in hay."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140  # kit gate: a valid entry is 1-140 characters, one line


def validate_entry(line):
    """Fail closed if ``line`` would break the kit gate or lose the punch.

    Checks the hard gate (1-140 chars, single line) plus the structure the
    score depends on: advice/consequence split at the semicolon, a concrete
    recurring bill, and the punch word last. Returns the line unchanged.
    """
    if not isinstance(line, str) or not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line or '')}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    advice, sep, consequence = line.partition(";")
    if not sep or not advice.strip() or not consequence.strip():
        raise ValueError("entry needs an advice;consequence hinge")
    if "$300 a month" not in consequence:
        raise ValueError("consequence must keep the concrete recurring bill")
    if not line.endswith("hay."):
        raise ValueError("punch word must land last")
    return line


def write_entry(line=LINE, path=OUTPUT_PATH):
    """Validate, then write ``line`` exactly as judged (no trailing newline)."""
    validate_entry(line)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
