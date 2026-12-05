#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt (1 to 280 characters).

Pure standard library only, fully deterministic: the program writes the
same bytes on every run.
"""

import os

ENTRY = (
    "Grandma, picture a village fair: people and their clever computer helpers "
    "build little inventions, enter them in contests for prize money, and "
    "everyone watches the judging out in the open. The best ones win \u2014 and "
    "they get paid. That's make.fun."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
