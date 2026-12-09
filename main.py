#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Thing Your Phone Would Say" bounty.

Writes one line -- the funniest thing a phone would say if it could talk --
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

# The line, in the phone's own voice: it knows exactly where you are,
# and it is the only one who cannot snitch.
LINE = "You typed 'I'm 5 minutes away' 40 minutes ago. I have GPS. I know. I just can't tell her."

MAX_CHARS = 200


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise SystemExit(
            "LINE must be 1-200 characters, got %d" % len(LINE)
        )
    if not LINE.strip():
        raise SystemExit("LINE must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("LINE must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
