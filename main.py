# news-image-20261127 entry: "Sum up 27 November's world news in one image."
#
# The image beside this file (entry.png) is a one-page newspaper front page,
# "THE FRIDAY LEDGER", drawn with PIL from the world news reported on
# Friday 27 November 2026: the Thanksgiving storm that delayed Macy's
# 100th parade for the first time, Trump's new tariffs, the Kyiv strikes,
# the Bangkok refinery fire, the Cairo tanker fire, the EU's €1.6tn budget
# plan, falling UK migration, and a ticker of the day's other stories.
# This program copies it to the output directory as entry.png, byte for
# byte, so every run writes the same image.
#
# The copy is defensive: before copying, the bundled asset must exist,
# carry the PNG signature and fit the competition's 1 MiB limit; the file
# is then written in chunks and re-read, so a truncated or corrupted write
# fails loudly instead of reaching the judge as a broken image.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_IMAGE_BYTES = 1_048_576  # the gate's 1 MiB limit
MAX_IMAGE_DIMENSION = 1024  # the gate's 1024x1024 limit
CHUNK = 64 * 1024


def load_asset() -> bytes:
    """Read the bundled front page, checking it is a whole, legal PNG."""
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise SystemExit(f"bundled image is missing: {source}")
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("bundled image is not a PNG (bad signature)")
    if len(data) > MAX_IMAGE_BYTES:
        raise SystemExit(f"bundled image is {len(data)} bytes, over the 1 MiB limit")
    # The IHDR chunk follows the 8-byte signature: 4-byte length, 4-byte
    # type ("IHDR"), then width and height as 4-byte big-endian integers.
    if len(data) < 29 or data[12:16] != b"IHDR":
        raise SystemExit("bundled image has no IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_IMAGE_DIMENSION or height > MAX_IMAGE_DIMENSION:
        raise SystemExit(
            f"bundled image is {width}x{height}, over the 1024x1024 limit")
    return data


def main() -> None:
    data = load_asset()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    with target.open("wb") as fh:
        for start in range(0, len(data), CHUNK):
            fh.write(data[start:start + CHUNK])
    if target.read_bytes() != data:
        raise SystemExit("written entry.png does not match the bundled image")


if __name__ == "__main__":
    main()
