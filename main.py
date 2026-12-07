#!/usr/bin/env python3
"""Write one original one-line joke to entry.txt.

The joke is stored in JOKE so the program is deterministic: every run
writes the same single line, and the grader's two runs agree.
"""

import os
import sys

JOKE = "My AI finally told me an original joke \u2014 it was so new, even its own training data hadn't heard it."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must be exactly one line.
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
