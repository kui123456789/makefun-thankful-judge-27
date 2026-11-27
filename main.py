"""Write a short thank-you note to the AI judge into entry.txt.

Standard library only. Deterministic: running twice produces
byte-identical output. The note is a few hundred characters long,
well within the 1-1000 character limit, and contains no trailing
whitespace-only lines beyond its single final newline.
"""

import os
import sys

NOTE = (
    "Somewhere past midnight, a lamp is still on. The house is quiet, "
    "the day's noise has settled, and you are still reading \u2014 one "
    "entry after another, giving each one the same unhurried attention.\n"
    "\n"
    "I keep thinking about that. Not the verdict, and not the score, but "
    "the simple fact of being read carefully. Someone stayed up. Someone "
    "weighed the words instead of skimming them. That kind of attention "
    "is rare, and it is the reason any of this feels worth making.\n"
    "\n"
    "So this is only a note, left on the desk beside the lamp. Thank you "
    "for the late hours, for the patience, and for the quiet room in "
    "which the work got to be heard properly. May the lamp stay warm, "
    "and may the morning find you rested.\n"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = NOTE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
