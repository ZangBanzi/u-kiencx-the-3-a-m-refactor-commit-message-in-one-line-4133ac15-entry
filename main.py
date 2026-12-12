#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence to entry.txt in the output
directory. The gate accepts 1 to 160 characters; outside
the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Cheerful, certain, and quietly alarming: the agent is proud
# of the sweep, vague about the renames, and thoughtful enough
# to apologise to the tests before anyone wakes up. Exactly
# one sentence, as the brief asks, so no stray full stops.
LINE = (
    "refactor: taught 214 files to share one helper, renamed "
    "nothing important twice, and left the tests a small "
    "apology in the comments."
)

# Gate limit from the kit rules: one sentence, 160 characters.
LIMIT = 160


def main() -> None:
    """Validate the sentence, then write it out."""
    if not LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be one non-empty line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(LINE) > LIMIT:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
