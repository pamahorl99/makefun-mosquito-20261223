#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes a single funny line (at most 100 characters), spoken by the
mosquito, naming the time, the place in the room, and the bite spot,
to /output/entry.txt.
"""
import os

LINE = (
    "3:11 a.m., curtain hem: your fan-bodyguard swung off duty; "
    "I bit the mole behind your left knee."
)
LIMIT = 100


def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
