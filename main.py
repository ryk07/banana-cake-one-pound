#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun program/v1 entry.

Writes one original classic banana cake recipe, built on one pound
(454 g) each of flour, butter, sugar, eggs and very ripe bananas,
to /output/entry.txt. Stdlib only, deterministic: the same bytes
every run. Paths resolve from this file, never from the cwd.
"""

import os

RECIPE = (
    "One-Pound Banana Cake.\n"
    "1 lb (454 g) each: plain flour, softened butter, caster sugar, eggs "
    "(8, shelled), very ripe bananas (4, black-skinned). Plus 1 tsp baking "
    "powder, 1/2 tsp soda, 1/2 tsp salt, 1 tsp vanilla.\n"
    "Heat oven to 180\u00b0C (160\u00b0C fan). Line a 900 g tin. Cream butter "
    "and sugar 4 min until pale and fluffy. Beat in eggs one by one, then "
    "vanilla. Mash bananas, a few lumps left. Fold in the dry goods in two "
    "lots, alternating with bananas; stop when no flour shows. Pour in; "
    "score a line down the centre so it splits neatly. Bake 55-60 min "
    "until deep gold; a skewer comes out clean. Cool 10 min.\n"
    "Variations: (1) Brown-butter pecan: brown the butter, fold in 75 g "
    "toasted pecans. (2) Chocolate swirl: swap 2 tbsp flour for cocoa, "
    "marble half the batter.\n"
    "Tips: (1) Moist crumb: bananas nearly black; under-ripe fruit bakes "
    "dry. (2) Even rise: cream the full 4 minutes; no peeking before "
    "45 min. (3) Banana flavour: mash, never blend; lumps carry flavour "
    "and salt lifts it."
)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote %d characters to %s" % (len(RECIPE), path))


if __name__ == "__main__":
    main()
