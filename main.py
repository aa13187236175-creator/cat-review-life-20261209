#!/usr/bin/env python3
"""The cat's one-line review of its human's life choices.

Writes a single line (at most 199 characters) to /output/entry.txt, in
the cat's own voice: career, hours, money and relationships, all judged
by feline standards. The turn lands at the end, where the sentence stops.
Deterministic output: identical bytes on every run.

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, not
only white space. This line is 171 characters.
"""
import os

LINE = (
    "Two stars. My human works 14-hour days, eats standing up, and calls "
    "the hamster wheel a career — then wonders why I knocked the "
    "spreadsheet off the desk. It had it coming."
)


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    write_entry()
