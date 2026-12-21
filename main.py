#!/usr/bin/env python3
"""Earned, Not Mined - one-line text micro entry.

Writes ENTRY_TEXT exactly as-is (no trailing newline) with a plain
open() in UTF-8, then chmods 0o644 so the scorer, running as a
different uid, can always read the output file.
"""
import argparse
import os
import stat
import sys

MAX_CHARS = 180
ENTRY_TEXT = 'Just when Bitcoin was king, AI stocks reclaim the crown—because their earnings are earned, not mined, and investors know where the money truly flows.'


def resolve_output_path(output_arg):
    if output_arg:
        if output_arg.endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--input", dest="input", default=None)
    parser.add_argument("--output", dest="output", default=None)
    args = parser.parse_args(argv)

    text = ENTRY_TEXT
    if len(text) > MAX_CHARS:
        print(f"entry exceeds {MAX_CHARS} chars: {len(text)}", file=sys.stderr)
        return 1

    out_path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
