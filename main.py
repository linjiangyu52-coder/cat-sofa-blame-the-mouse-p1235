"""Write the entry image to /output/entry.png.

The picture: an orange tabby sits beside a wrecked teal sofa, eyes wide
with innocence, one paw pointing accusingly at the tiny toy mouse on the
cushion — while a tuft of the sofa's stuffing hangs from its own whisker.
The cushion is slashed open, a second cushion lies toppled on the rug,
and orange fur and white stuffing trail from the sofa to the cat. The
cat blames the mouse; the whisker says otherwise.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "blame-the-mouse.png")
TARGET = "/output/entry.png"
MAX_BYTES = 1_048_576  # the gate: at most 1 MiB
MAX_SIDE = 1024        # the gate: at most 1024 by 1024 pixels
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path: str) -> tuple[int, int]:
    """Return (width, height), refusing anything the gate would refuse."""
    size = os.path.getsize(path)
    assert 0 < size <= MAX_BYTES, f"image is {size} bytes, gate allows {MAX_BYTES}"
    with open(path, "rb") as handle:
        header = handle.read(24)
    assert header[:8] == PNG_SIGNATURE, "image is not a PNG"
    assert header[12:16] == b"IHDR", "PNG has no IHDR chunk first"
    width, height = struct.unpack(">II", header[16:24])
    assert 0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE, (
        f"image is {width}x{height}, gate allows {MAX_SIDE}x{MAX_SIDE}"
    )
    return width, height


def main() -> None:
    width, height = check_png(SOURCE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    written = check_png(TARGET)
    assert written == (width, height), "copy changed the image"
    print(f"wrote {TARGET}: {width}x{height} PNG, {os.path.getsize(TARGET)} bytes")


if __name__ == "__main__":
    main()
