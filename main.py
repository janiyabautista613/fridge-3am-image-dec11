#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

The artwork (entry.png, committed next to this file) shows the inside of a
fridge at 3 a.m.: the leftovers caught mid secret-meeting, the milk standing
guard with a flashlight, and the cake hiding the fork behind its back.

Stdlib only: the grader has no Pillow, so this program simply copies the
pre-rendered PNG into the output directory.
"""

import os
import shutil
from pathlib import Path


def find_source() -> Path:
    """Locate the committed artwork next to this file (cwd as a fallback)."""
    candidates = [
        Path(__file__).resolve().parent / "entry.png",
        Path.cwd() / "entry.png",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("entry.png not found next to main.py or in cwd")


def main() -> None:
    source = find_source()
    # Sanity-check the gate limits before writing anything out.
    data_head = source.read_bytes()[:8]
    if data_head != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if source.stat().st_size > 1_048_576:
        raise ValueError("entry.png exceeds the 1 MiB gate limit")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Copy via a temp name then rename, so a partial file is never scored.
    tmp_path = output_dir / ".entry.png.tmp"
    shutil.copyfile(source, tmp_path)
    tmp_path.replace(output_dir / "entry.png")


if __name__ == "__main__":
    main()
