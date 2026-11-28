"""Copy the pre-rendered front page to the output directory.

The image (entry.png) is a 1024x1024 newspaper front page summing up
Friday 27 November 2026, drawn from scratch in HTML/CSS/SVG and rendered
with Playwright. This program only copies it to $MAKEFUN_OUTPUT_DIR.
"""
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def _png_dimensions(data: bytes) -> tuple:
    """Return (width, height) from a PNG IHDR chunk, stdlib only."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SRC.read_bytes()
    width, height = _png_dimensions(data)
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    if len(data) > 1048576:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    dest = out_dir / "entry.png"
    dest.write_bytes(data)
    print(f"wrote {dest} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
