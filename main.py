#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry runner.

Reads the single joke line from entry.txt next to this script and writes
it to <output_dir>/entry.txt. The output directory defaults to /output
(the path the sealed scorer reads) and can be overridden with the first
command-line argument, which is handy for local testing.

Standard library only. Deterministic: the same entry.txt always produces
the same output bytes.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE_FILE = HERE / "entry.txt"


def main() -> int:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    text = LINE_FILE.read_text(encoding="utf-8").strip()
    if not text:
        print("error: entry.txt is empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(f"error: entry is {len(text)} characters, over the 280 limit",
              file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
