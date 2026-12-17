"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Round 3 changes the mechanism. The sofa is now a crime scene: the
seat cushion is torn open, stuffing is piled on the seat and the
floor with a trail leading to the dog, and yellow evidence markers
number every pile, including the fluff still stuck to his ear. The
golden sits in the spotlight, deadpan, and the caption does the
denying: "My lawyer says I don't have to answer that."

The picture is a composite of freely licensed Pexels photos (the
dog 33145687, the sofa 8135269, stuffing texture from a fibre
close-up 13717225), cut out and layered offline, then graded and
captioned. Image generation was tried first and blocked, so no
image model output is used. The finished 1024x1024 PNG ships in
this repo as cartoon.png, and this program checks it against the
gate and writes it to $MAKEFUN_OUTPUT_DIR/entry.png (default
/output/entry.png).
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "cartoon.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
MAX_BYTES = 1_048_576


def check_png(path):
    with open(path, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry is {len(data)} bytes, gate is {MAX_BYTES}")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("asset is not a PNG")
    if data[12:16] != b"IHDR":
        raise ValueError("asset PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry is {width}x{height}, gate is 1024x1024")
    return len(data)


def main():
    size = check_png(ASSET)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(ASSET, OUT)
    # Read the copy back so a truncated write fails here, not at the gate.
    written = check_png(OUT)
    if written != size:
        raise ValueError(f"copy is {written} bytes, asset is {size}")
    print(f"wrote {OUT} ({size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
