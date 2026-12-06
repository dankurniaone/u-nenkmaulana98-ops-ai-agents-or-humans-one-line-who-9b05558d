#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Humans earn more by 2027: agents write the contract in 4 seconds, "
    "but the human who signs it bills $400 an hour, because being the "
    "one who goes to jail is the last job that cannot be automated."
)


def main():
    assert 1 <= len(LINE) <= 280, "line must fit the 1-280 char gate"
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
