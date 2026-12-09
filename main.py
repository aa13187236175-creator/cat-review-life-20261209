#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life to /output/entry.txt.

One line, at most 199 characters, in the cat's own voice: the career,
the hours, the money and the relationships all go through feline judgment.
Deterministic: same bytes every run.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
199 characters, not only white space; this line is 185 characters.
"""
import os

LINE = (
    "Two stars. My human works 14-hour days, eats standing up, and calls "
    "the hamster wheel a career — yet still expects me to be impressed by "
    "a spreadsheet. I knocked it off the desk anyway."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
