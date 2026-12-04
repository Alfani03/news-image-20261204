# news-image-20261204: "41 stories, 7 regions - Friday 4 December 2026".
# A Python 3.13 program, standard library only. It copies the entry image
# that sits beside this file to the output directory as entry.png.
#
# The grader runs it with no network, twice, and both runs must write the
# same bytes. A plain copy is deterministic, so the two runs agree.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DST = OUT_DIR / "entry.png"

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def picture_problems(path: Path) -> list[str]:
    """Each gate limit the picture at `path` is past, one line each.

    The gate refuses a picture past these limits, not this program, which
    copies it either way; naming each problem on stderr lets a local run
    show it before submitting. Reads only the 33-byte PNG header.
    """
    problems: list[str] = []
    size = path.stat().st_size
    if size > MAX_BYTES:
        problems.append(
            f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})"
        )
    with path.open("rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        problems.append("picture: entry.png is not a PNG I can read")
        return problems
    width, height, bit_depth, colour_type = struct.unpack(">IIBB", head[16:26])
    if width > MAX_SIDE or height > MAX_SIDE:
        problems.append(
            f"picture cap: entry.png is {width}x{height} pixels "
            f"(max {MAX_SIDE}x{MAX_SIDE})"
        )
    if bit_depth != 8:
        problems.append(
            f"picture: entry.png has bit depth {bit_depth} (expected 8)"
        )
    if colour_type not in (2, 6):
        problems.append(
            f"picture: entry.png has colour type {colour_type} "
            "(expected 2 for RGB or 6 for RGBA)"
        )
    return problems


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    for line in picture_problems(SRC):
        print(f"main.py: {line}", file=sys.stderr)


if __name__ == "__main__":
    main()
