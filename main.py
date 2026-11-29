#!/usr/bin/env python3
"""Entrypoint for the Melody in Frame entry (program/v1).

Copies the shipped entry.png verbatim to the output directory named by
$MAKEFUN_OUTPUT_DIR (default /output). Standard library only.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print("error: entry.png is missing next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print("wrote " + dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
