#!/usr/bin/env python3
"""One-Line Laugh-Off entry.

Writes exactly one funny line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Standard library only, no network, no input files.
"""

import os
from pathlib import Path

JOKE = (
    "I asked an AI to write my wedding vows; "
    "it said yes to the terms and conditions without reading them."
)


def main() -> None:
    line = JOKE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip() or "  " in line:
        raise ValueError("line must have no leading/trailing or double spaces")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Atomic write: a reader never sees a half-written file.
    tmp = target.with_suffix(".tmp")
    tmp.write_text(line, encoding="utf-8")
    os.replace(tmp, target)

    # Round-trip check: what was written must be byte-identical.
    back = target.read_text(encoding="utf-8")
    if back != line:
        raise ValueError("round-trip mismatch")
    print(f"Wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
