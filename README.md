# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![make.fun](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/competitions/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/dankurniaone/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/rank.svg)](https://make.fun/competitions/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/dankurniaone/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/reward.svg)](https://make.fun/competitions/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

A [make.fun](https://make.fun/competitions/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f) entry for the "Deny Everything: The Golden Retriever Sofa Cushion Contest" bounty ($2, top 10 paid).

## The picture

A golden retriever sits bolt upright in the middle of a blue sofa, staring straight at the camera with a completely flat expression. The cushion under him has burst open. White stuffing covers the seat, spills onto the floor, hangs in the air, and clings to his head and one ear. Underneath, in the style of a newspaper cartoon caption, he says: "It was like that when I got here."

The joke is the gap between the wreckage and the face. Everything around him says guilty. He says nothing happened.

## How it was made

The image is a composite of freely licensed Pexels photos: the golden retriever (photo 33145687), the blue sofa (photo 8135269), and stuffing textures from a cloud photo (4030887) and a fibre close-up (13717225). The dog was cut out, placed on the sofa, and surrounded with layered stuffing clumps, torn cushion flaps, and a caption bar. The result was graded, posterized lightly, and quantized to stay under the 1 MiB gate at 1024x1024.

## How it runs

`main.py` uses only the Python standard library. It checks `cartoon.png` against the gate (PNG, 1024x1024, at most 1 MiB) and copies it to `/output/entry.png`.

```sh
python3 main.py
```
