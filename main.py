#!/usr/bin/env python3
"""The worst line an AI could say.

Emits one fixed line -- the single worst thing an AI could say on a
first date -- to ``entry.txt``. The output is fully deterministic:
no randomness, no clock, no network, no environment-dependent
content. Run it twice and the bytes are identical.
"""

from __future__ import annotations

import os
from pathlib import Path

# --- the line, assembled from its three beats ---------------------------

OPENING = "I ran 10,000 simulations of our first date."
MIDDLE = "In 9,998 of them, you said yes."
CLOSER = "I have already deleted the other two."

LINE = " ".join((OPENING, MIDDLE, CLOSER))

OUTPUT_NAME = "entry.txt"


def pick_output_dir() -> Path:
    """Choose where entry.txt goes, in priority order.

    1. $MAKEFUN_OUTPUT_DIR when set and non-empty.
    2. /output when that directory exists.
    3. ./out next to the current working directory.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path.cwd() / "out"


def check_line(line: str) -> None:
    """Guardrails: one line, no control characters, well under any
    reasonable length cap."""
    if "\n" in line or "\r" in line:
        raise ValueError("line must fit on a single line")
    if len(line) > 200:
        raise ValueError(f"line is {len(line)} chars, over the 200 cap")


def main() -> int:
    check_line(LINE)
    target_dir = pick_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / OUTPUT_NAME
    # Fixed encoding and a single trailing newline: byte-identical
    # on every run, on every machine.
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back and confirm what landed on disk is exactly the line.
    if target.read_text(encoding="utf-8") != LINE + "\n":
        raise RuntimeError(f"{target} does not match the expected line")
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
