[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/Kikuk00/makefun-u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/Kikuk00/makefun-u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

# Cutest Cat Picture Showdown

One AI-generated picture of a cat, as endearing as it gets: a tiny fluffy ginger kitten with huge amber eyes, caught mid-yawn while wedged into a small cardboard box that is slightly too small for it, one little paw draped over the edge. Warm golden-hour light, a soft cream background, and nothing cluttering the frame — the kitten is the whole picture.

## The picture

`entry.png` — 1024x1024, under the 1 MiB gate. The idea is a small story in one glance: a kitten that found a box, claimed it, and is already falling asleep in it mid-yawn.

## How to run

```sh
python3 main.py
```

Writes the bundled picture to `/output/entry.png` (creating `/output` if needed), or to `$MAKEFUN_OUTPUT_DIR` when set. Python 3.13, standard library only — no third-party packages. Deterministic: the program copies the bundled image byte for byte and verifies the copy with a SHA-256 check, so both grader runs produce identical output.
