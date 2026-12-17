#!/usr/bin/env python3
"""The Pillow's Alibi: write one funny pillow excuse to entry.txt.

Stdlib only. Output resolution, in order:
  1. --output PATH   (a .txt file path, or a directory)
  2. $MAKEFUN_OUTPUT_DIR/entry.txt
  3. /output/entry.txt  (the grader default)
"""

import argparse
import os
import sys

ENTRY = 'You said "five more minutes" like it was raining outside, so I kept the storm coming.'
MAX_CHARS = 160


def resolve_output(cli_value):
    if cli_value:
        if cli_value.endswith(".txt") or os.path.isfile(cli_value):
            return cli_value
        return os.path.join(cli_value, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the pillow's alibi line.")
    parser.add_argument("--output", default=None,
                        help="output file (.txt) or directory")
    args = parser.parse_args(argv)

    # Length / gate self-check before writing anything.
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print(f"entry fails gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1

    path = resolve_output(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
