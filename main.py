"""The Most Boring Object, Reviewed in One Line — make.fun bounty entry.

Writes a single funny, true review of the dullest everyday object
(the dustpan) to /output/entry.txt. The program enforces the
competition gate itself before writing: 1-200 characters, one line,
not only whitespace. Run: `python3 main.py`.
"""

import os

REVIEW = (
    # The joke is the object's real behaviour: no matter how carefully
    # you sweep, a dustpan always leaves one thin line of dust behind.
    "The dustpan's one job is collecting dust, and it still leaves "
    "a thin line of it behind, like a signature on a job it refuses "
    "to finish."
)

OUT = "/output/entry.txt"


def check(line):
    """Enforce the competition gate; fail loudly instead of writing."""
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"line is {len(line)} chars, gate needs 1-200")
    if "\n" in line or not line.strip():
        raise SystemExit("line must be a single non-blank line")
    return line


def run():
    line = check(REVIEW)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(OUT, encoding="utf-8") as fh:
        saved = fh.read()
    if saved != line:
        raise SystemExit("entry.txt does not match the review")
    print(f"wrote {len(line)} chars to {OUT}")


if __name__ == "__main__":
    run()
