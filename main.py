#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry generator.

Writes the recipe (<=1000 characters) to /output/entry.txt.

Recipe facts, verified twice:
- 1 lb = 454 g for each of the five main ingredients.
- 9 large eggs, shelled, weigh ~450 g, i.e. 1 lb / 454 g.
- 4-5 very ripe bananas, peeled, weigh ~454 g (1 lb).
- 5 x 454 g = 2,270 g of batter, so it is divided between TWO 23x13 cm
  loaf tins; one tin would overflow.
- 175C = 350F. Bake 55-65 min; a skewer showing moist crumbs means done.
"""

import os

ENTRY = """Flour 1 lb/454 g, butter 1 lb/454 g, sugar 1 lb/454 g, eggs 1 lb/454 g (9 large), very ripe bananas 1 lb/454 g (4-5, black-skinned, mashed), 1 tsp baking powder, 1/2 tsp bicarb, 1/2 tsp salt.
Oven 175C/350F; grease and line two 23x13 cm loaf tins. Cream butter and sugar 4 min till pale. Add eggs one at a time, then banana. Fold sifted flour in two batches till gone. Bake 55-65 min till gold; skewer shows moist crumbs, tops spring back. Cool 10 min in tins, then on a rack. Slice warm: tender buttery crumb, banana deep, caramel-sweet.
VARIATIONS: (1) Chocolate-espresso swirl: marble 100 g dark chocolate with 1 tsp instant espresso through half; bitterness makes banana taste sweeter. (2) Rum and raisin: soak 80 g raisins in 2 tbsp rum, fold in.
TIPS: (1) Moist crumb - pull at moist crumbs; a dry skewer is overbaked. (2) Even rise - cold eggs sink the rise; room temperature, cream a full 4 min. (3) Banana flavour - black skins only; rough mashing leaves banana pockets that bake into jam."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    for ingredient in ("flour", "butter", "sugar", "eggs", "banana"):
        assert ingredient in text.lower(), f"missing ingredient: {ingredient}"
    assert text.count("454") == 5, "each of the 5 ingredients needs its gram amount"
    assert text.count("1 lb") == 5, "each of the 5 ingredients needs its pound amount"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_path = os.path.join(os.path.dirname(__file__), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
