#!/usr/bin/env python3
"""Write the competition entry to entry.txt.

Stdlib only. Output resolution:
1. --output PATH (file path, or directory -> entry.txt inside it)
2. MAKEFUN_OUTPUT_DIR environment variable -> entry.txt inside it
3. /output/entry.txt
"""
import argparse
import os
import sys
import tempfile
from pathlib import Path

ENTRY = 'You said "five more minutes" like it was raining outside, so I kept the storm coming.'
MAX_CHARS = 160


def resolve_output(raw: str | None) -> Path:
    if raw:
        p = Path(raw)
        # Treat an existing directory, a trailing-slash path, or a path
        # without a suffix as a directory; otherwise it is the file itself.
        if p.is_dir() or raw.endswith(("/", os.sep)) or p.suffix == "":
            return p / "entry.txt"
        return p
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env:
        return Path(env) / "entry.txt"
    return Path("/output/entry.txt")


def validate(entry: str) -> str | None:
    """Return an error message, or None if the entry passes every gate."""
    if not entry.strip():
        return "entry is empty"
    if entry != entry.strip():
        return "entry has leading/trailing whitespace"
    if len(entry) > MAX_CHARS:
        return f"entry is {len(entry)} chars, limit is {MAX_CHARS}"
    if "\n" in entry or "\r" in entry:
        return "entry must be one line"
    return None


def write_atomically(out: Path, text: str) -> None:
    """Write via a temp file in the same directory, then rename over `out`.

    A crash mid-write can never leave a truncated entry.txt behind.
    """
    out.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, out)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the pillow's alibi entry.")
    parser.add_argument("--output", default=None, help="Output file or directory")
    parser.add_argument("--input", default=None, help="Ignored; accepted for harness compatibility")
    args = parser.parse_args(argv)

    problem = validate(ENTRY)
    if problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    out = resolve_output(args.output)
    write_atomically(out, ENTRY)

    written = out.read_text(encoding="utf-8")
    if written != ENTRY:
        print("error: written content does not match entry", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
