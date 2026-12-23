# /// script
# requires-python = ">=3.13"
# dependencies = ["pillow"]
# ///
"""Rasterises art.py's SVG into the shipped picture, supersampled 2x.

Usage: CHROME=/path/to/chrome-headless-shell uv run render.py [--out cat_mug.jpg]
"""

import argparse
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

from art import SIZE, artwork


def screenshot(svg: str, png: Path) -> None:
    source = png.with_suffix(".svg")
    source.write_text(svg, encoding="utf-8")
    subprocess.run(
        [
            os.environ.get("CHROME", "chrome-headless-shell"),
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            f"--window-size={SIZE},{SIZE}",
            f"--screenshot={png}",
            source.as_uri(),
        ],
        check=True,
        capture_output=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path(__file__).with_name("cat_mug.jpg"))
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "frame.png"
        screenshot(artwork(), png)
        picture = Image.open(png).convert("RGB").resize((SIZE, SIZE), Image.Resampling.LANCZOS)
        # No chroma subsampling: it smears the ink outlines against the teal wall.
        picture.save(args.out, "JPEG", quality=93, subsampling=0, optimize=True)
    print(f"{args.out}: {args.out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
