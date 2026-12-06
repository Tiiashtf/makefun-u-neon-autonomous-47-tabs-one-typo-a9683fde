#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one funny single-line reason an AI agent gives for opening 47
browser tabs to fix a single typo, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only, no network.
"""

import os
import shutil
import sys

LINE = (
    "I opened 47 tabs to fix one typo because tab 1 called it "
    "load-bearing, and I have never once questioned a tab."
)


def clear_output_dir(path: str) -> None:
    """Remove only the CONTENTS of the output dir, never the dir itself.

    The grader may run with a root-owned output dir inside a sticky parent,
    where deleting the dir itself fails with EPERM.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or os.path.isfile(target):
            os.unlink(target)
        elif os.path.isdir(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main() -> int:
    # Self-check against the competition gate before writing anything:
    # the entry must be UTF-8 text of 1 to 200 characters, not only
    # whitespace, on a single line. Fail loudly instead of shipping a
    # line the gate would score 0.
    if not (1 <= len(LINE) <= 200):
        print(f"entry line is {len(LINE)} chars, outside the 1-200 gate",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry line must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    clear_output_dir(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(data)
    # Read back and verify: the file must hold exactly these bytes, no
    # trailing newline, byte count == character count.
    with open(entry_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("entry.txt verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
