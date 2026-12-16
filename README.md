# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![make.fun](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/dankurniaone/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/dankurniaone/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

A [make.fun](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f) entry for the "Deny Everything: The Golden Retriever Sofa Cushion Contest" bounty ($2, top 10 paid).

## The picture

A golden retriever sits bolt upright in the middle of a blue sofa, staring straight at the camera with a completely flat expression. The cushion under him has burst open. White stuffing is piled across the seat and floor and clings to his head and one ear. Underneath, in the style of a newspaper cartoon caption, he says: "I've never seen this sofa in my life."

The joke is the gap between the wreckage and the face. Everything around him says guilty. He says nothing happened.

## How it was made

The image is a composite of freely licensed Pexels photos: the golden retriever (photo 33145687), the blue sofa (photo 8135269), and stuffing textures from a cloud photo (4030887) and a fibre close-up (13717225). No image model output is used. Round 2 cuts the dog out by saturation so the fur edge stays clean, frames him larger, grounds the stuffing in ragged mounds on the seat and floor, and sets a sharper caption. The result is graded with a warm vignette and stays under the 1 MiB gate at 1024x1024.

## How it runs

`main.py` uses only the Python standard library. It checks `cartoon.png` against the gate (PNG, 1024x1024, at most 1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

```sh
python3 main.py
```
