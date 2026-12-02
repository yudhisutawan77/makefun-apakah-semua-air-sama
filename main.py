#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line entry writer.

Writes a single Indonesian one-liner answering whether all water is the
same (and why) to the grader's output location, then prints it.
"""

import os
import sys
from pathlib import Path

# Three beats, one punchline: rain is free, bottled water has a price,
# tears are priceless -- only the chemistry is the same.
SKY_BEAT = "yang jatuh dari langit gratis"
BOTTLE_BEAT = "yang di botol Rp5 ribu"
TEAR_BEAT = "yang di matamu tak ternilai"
PUNCHLINE = "cuma rumus kimianya yang sama"


def build_entry() -> str:
    """Assemble the one-liner from its beats and punchline."""
    beats = ", ".join((SKY_BEAT, BOTTLE_BEAT, TEAR_BEAT))
    return f"Tidak: {beats} — {PUNCHLINE}."


def pick_output_location() -> Path:
    """Pick where entry.txt goes, in grader order.

    1. $ENTRY_OUT -- a file path, or a directory holding entry.txt.
    2. $MAKEFUN_OUTPUT_DIR/entry.txt
    3. /output/entry.txt
    4. ./entry.txt as a last resort (the grader's filesystem is read-only,
       so this branch should never be the one that fires there).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.is_dir() or entry_out.endswith("/"):
            return candidate / "entry.txt"
        return candidate

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "entry.txt"


def check_entry(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-140 chars, not only whitespace."""
    if not text or text.strip() == "":
        raise ValueError("entry text is empty")
    if len(text) > 140:
        raise ValueError(f"entry text is {len(text)} chars, over the 140 cap")
    text.encode("utf-8")


def main() -> int:
    entry_line = build_entry()
    check_entry(entry_line)
    target = pick_output_location()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry_line, encoding="utf-8")
    sys.stdout.write(entry_line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
