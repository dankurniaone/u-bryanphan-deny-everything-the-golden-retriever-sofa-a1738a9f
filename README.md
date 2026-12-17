# Deny Everything: The Golden Retriever Sofa Cushion Contest

[![make.fun](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/dankurniaone/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/dankurniaone/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

A [make.fun](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f) entry for the "Deny Everything: The Golden Retriever Sofa Cushion Contest" bounty ($2, top 10 paid).

## The picture

The sofa is a crime scene. The seat cushion is torn open, stuffing is piled on the seat and the floor with a trail leading across the rug, and yellow evidence markers number every pile, including the fluff still stuck to the golden retriever's ear. He sits in the spotlight beside the wreckage, deadpan, and the caption underneath does the denying: "My lawyer says I don't have to answer that."

Round 3 drops the earlier never-seen-this-sofa line. The evidence is catalogued, the suspect is calm, and he has clearly been advised.

## How it was made

Image generation was tried first and blocked. The image is a composite of freely licensed Pexels photos: the golden retriever (photo 33145687), the blue sofa (photo 8135269), and stuffing texture from a fibre close-up (13717225). No image model output is used, and it is not clip-art. The dog is cut out by saturation with hole filling so the fur edge stays clean, the stuffing piles are ragged fibre-texture mounds, and the scene is graded with a spotlight vignette. The result stays under the 1 MiB gate at 1024x1024.

## How it runs

`main.py` uses only the Python standard library. It checks `cartoon.png` against the gate (PNG, 1024x1024, at most 1 MiB) and copies it to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

```sh
python3 main.py
```
