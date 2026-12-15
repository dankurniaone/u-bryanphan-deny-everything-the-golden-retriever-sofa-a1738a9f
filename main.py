"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

One square picture. A golden retriever sits bolt upright in the middle
of a blue sofa, deadpan, staring straight at whoever just walked in.
The centre cushion has burst open under him. White stuffing is piled
on the seat, spilling onto the floor, floating in the air, and stuck
to his head and one ear. The caption underneath does the denying:
"It was like that when I got here."

The picture is a composite of freely licensed Pexels photos (the dog,
the sofa, and the stuffing texture), cut out and layered offline, then
graded and captioned. No image model output is used. The finished
1024x1024 PNG ships in this repo as cartoon.png, and this program
checks it against the gate and writes it to /output/entry.png.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "cartoon.png")
OUT = "/output/entry.png"
MAX_BYTES = 1_048_576


def check_png(path):
    with open(path, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry is {len(data)} bytes, gate is {MAX_BYTES}")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("asset is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry is {width}x{height}, gate is 1024x1024")
    return len(data)


def main():
    size = check_png(ASSET)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(ASSET, OUT)
    # Read the copy back so a truncated write fails here, not at the gate.
    written = check_png(OUT)
    if written != size:
        raise ValueError(f"copy is {written} bytes, asset is {size}")
    print(f"wrote {OUT} ({size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
