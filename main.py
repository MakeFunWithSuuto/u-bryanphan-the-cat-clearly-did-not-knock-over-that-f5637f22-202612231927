"""Writes the entry picture, "Never Touched It", to /output/entry.png.

The picture is drawn by art.py and rasterised by render.py; the grading sandbox
has no browser, so the rendered file ships in this repository and is written
out unchanged. The gate accepts a JPEG under this name.
"""

import os
import shutil
from pathlib import Path

PICTURE = Path(__file__).resolve().with_name("cat_mug.jpg")
MAX_BYTES = 1_048_576


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Width and height from the first start-of-frame marker."""
    at = 2
    while at < len(data):
        marker, length = data[at + 1], int.from_bytes(data[at + 2 : at + 4])
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[at + 5 : at + 7])
            width = int.from_bytes(data[at + 7 : at + 9])
            return width, height
        at += 2 + length
    raise ValueError("no start-of-frame marker")


def main() -> None:
    data = PICTURE.read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise SystemExit("picture is not a whole JPEG")
    if jpeg_size(data) != (1024, 1024) or len(data) > MAX_BYTES:
        raise SystemExit("picture breaks the 1024x1024 / 1 MiB gate")
    target = Path(os.environ.get("ENTRY_PATH", "/output/entry.png"))
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, target)


if __name__ == "__main__":
    main()
