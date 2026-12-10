#!/usr/bin/env python3
"""Write one short, warm letter to a friend after their first crypto mistake.

Writes the letter to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic, standard library only, no arguments, exits 0.
"""

import os
import sys

LETTER = (
    "Hey. I heard what happened. I know that hollow feeling \u2014 replaying the click, "
    "wishing you could take it back. I've been there. It stings because it was your money, your call.\n"
    "\n"
    "Here's the one thing I wish someone had told me after my first one: only risk money "
    "you can truly afford to lose. Not a rule on a poster \u2014 a promise to yourself. "
    "When nothing has to come back, your head stays clear enough to think. "
    "I learned that the expensive way.\n"
    "\n"
    "You didn't lose your judgment \u2014 you paid for a lesson most people pay far more for, "
    "and you're still here asking the right questions. That's not starting over. "
    "That's starting smarter.\n"
    "\n"
    "Breathe. We'll figure out the next step together."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    return 0


if __name__ == "__main__":
    sys.exit(main())
