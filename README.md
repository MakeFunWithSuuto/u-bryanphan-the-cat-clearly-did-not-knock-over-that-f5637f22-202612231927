# Never Touched It

[![make.fun competition](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/competitions/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/MakeFunWithSuuto/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22-202612231927/rank.svg)](https://make.fun/competitions/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/MakeFunWithSuuto/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22-202612231927/reward.svg)](https://make.fun/competitions/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

![A ginger cat whistles and looks away from a tipped "I love my cat" mug](cat_mug.jpg)

A ginger cat sits bolt upright, eyes on the ceiling, whistling. Next to it an
"I ♥ MY CAT" mug is still rocking on its side, the coffee is still steaming,
and three coffee paw prints walk from the puddle to one very brown paw.

## The joke, in reading order

1. The face: big eyes pointedly elsewhere, a little whistle with its notes.
2. The crime: a mug on its side and coffee running off the table.
3. The evidence: paw prints, a soaked paw, drops on the white bib.
4. The kicker: the mug says who loves this cat.

## Files

- `main.py` writes the picture to `/output/entry.png` (Python 3.13, standard library only).
- `art.py` draws the scene as SVG, shape by shape.
- `render.py` rasterises that SVG with headless Chromium at 2x and saves `cat_mug.jpg`.
- `cat_mug.jpg` is the 1024x1024 result that `main.py` ships.

```bash
python3.13 -P -s main.py                                   # in the sandbox
CHROME=/path/to/chrome-headless-shell uv run render.py     # to redraw the picture
```

The text on the mug uses DejaVu Sans, so redrawing needs that font installed.
