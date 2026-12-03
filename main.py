#!/usr/bin/env python3
"""Your Cat's Honest Review of You — make.fun entry.

The entry is one fixed line: the honest review a cat would give its
human. This program is only the delivery mechanism: it writes that one
line to ``<output>/entry.txt`` so the competition's judge can read it.
It does not generate text, choose between alternatives, or alter the
line in any way — the review below is the entry, word for word.

Run it:

    python3 main.py [--output <dir>] [--check]

``--output`` defaults to ``$MAKEFUN_OUTPUT_DIR`` and then to
``/output``. ``--check`` validates the line against the competition's
gate (1-120 characters, one line, not only whitespace) and against the
judge's tight-writing bar (exactly one sentence, setup folded into the
punchline) and exits without writing anything. The file is written
with no trailing newline, so it holds exactly the one line and
nothing else.
"""

import argparse
import os
import sys

LINE = (
    "He leaves a warm laptop and one bare ankle under the duvet, "
    "then complains when I use them at 3am \u2014 two stars."
)
# Why this line: the cat's verdict on its human, in review form.
# Setup: the human leaves two gifts — a warm laptop, a bare ankle
# under the duvet. Twist: he complains when the cat uses them, at
# 3am — the cat's logic is that the gifts were left for it, and the
# complaint is the betrayal. Two concrete feline details (warm
# laptop, bare ankle under the duvet) plus the 3am hour do the work;
# nothing here is can-opener or empty-bowl material. One sentence,
# 110 characters, "two stars" makes it unmistakably a review.

MAX_CHARS = 120


def check(line):
    """Return a list of gate violations for `line` (empty means valid)."""
    problems = []
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append(
            "line is %d chars, gate allows 1-%d" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if not line.strip():
        problems.append("line must not be only whitespace")
    if line != line.strip():
        problems.append("line must not start or end with whitespace")
    # The judge rewards tight one-sentence writing, so the entry must
    # be exactly one sentence: a single sentence terminator.
    if sum(line.count(mark) for mark in ".!?") != 1:
        problems.append("line must be exactly one sentence")
    return problems


def main(argv=None):
    """Validate the line, then write it to entry.txt in the output dir."""
    parser = argparse.ArgumentParser(
        description="Write the one-line cat review to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the line and exit without writing",
    )
    args = parser.parse_args(argv)

    bad = check(LINE)
    if bad:
        raise SystemExit("invalid line: " + "; ".join(bad))

    if args.check:
        print(
            "valid: %d chars, %d words, one sentence"
            % (len(LINE), len(LINE.split()))
        )
        print(LINE)
        return 0

    os.makedirs(args.output, exist_ok=True)
    path = os.path.join(args.output, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print("wrote %s: %d chars, %d words" % (path, len(LINE), len(LINE.split())))
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
