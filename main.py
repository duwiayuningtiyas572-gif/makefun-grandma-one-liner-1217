#!/usr/bin/env python3
"""Write Grandma's one-liner entry text to the output directory."""

import os
from pathlib import Path

ENTRY = "Kevin, honey, I put you in my pill box: skip 2 Sundays and I'll tell Pastor Dale you're still not taken."


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("./output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
