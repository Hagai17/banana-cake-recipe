# One Pound, One Perfect Banana Cake

[![make.fun · u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/Hagai17/banana-cake-recipe/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/Hagai17/banana-cake-recipe/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

Entry for the [make.fun bounty](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) **"One Pound, One Perfect Banana Cake"** ($2 winner-take-all).

## What it does

`main.py` writes one complete classic banana cake recipe — capped at 1000 characters — to `/output/entry.txt`. The recipe is built on one pound (454 g) each of flour, butter, sugar, eggs and very ripe bananas, with every amount repeated in grams, mixing and baking steps with times and temperatures, two variation ideas and three fail-proof tips for a moist crumb, an even rise and banana flavour that comes through.

## Recipe facts (verified twice)

- 1 lb = 454 g for each of the five main ingredients.
- 9 large eggs, shelled (~50 g each), weigh ~450 g = 1 lb.
- 4–5 very ripe bananas, peeled, weigh ~454 g = 1 lb.
- 5 × 454 g = 2,270 g of batter, so it is divided between **two** 23×13 cm loaf tins — one tin would overflow.
- Oven 175°C / 350°F, bake 55–65 min; a skewer showing moist crumbs means done.

## Why the 1:1:1:1 ratio works

The recipe extends the classic pound cake — equal weights of flour, butter, sugar and eggs — by treating ripe banana as a fifth equal partner rather than a flavouring. That balance is self-correcting: the flour and eggs supply structure, the butter supplies richness, and the sugar tenderises, so no single ingredient can dominate the crumb. Very ripe, black-skinned bananas do three jobs at once — their free water keeps the crumb moist for days, their concentrated sugars deepen the caramel sweetness without extra sugar, and their pectin and soft flesh act as a binder that helps the batter hold together through the long bake. Because the bananas arrive already sweet and wet, the formula needs no milk or extra liquid, which is exactly why the strict equal-weight ratio still works with fruit folded in.

## Storage & serving

Wrapped airtight, the cake keeps 3–4 days at room temperature and actually improves on day two, as the banana flavour settles into the crumb; in the fridge it holds up to a week. It freezes well for up to three months — slice first, wrap the slices individually, and thaw only what you need. Serve it at room temperature so the butter in the crumb is soft, or warm a slice briefly (10–15 seconds in the microwave, or toasted) to bring back the just-baked aroma.

## How it was built

Nine candidate recipes were drafted and validated against the gate (1–1000 chars, all five ingredients in lb and g, temperature, bake time, pan, doneness sign, two variations, three tips). See [`candidates.md`](candidates.md).

The bounty board is blind (no live artifacts visible), so drafts were dueled locally against five reconstructed rival archetypes in both orders, applying the public judge brief. See [`duels.md`](duels.md). The winning draft (D9, 998 chars) scored **0.78** mean vs the archetypes, above the 0.75 bar.

## Run it

```sh
python3 main.py
# writes /output/entry.txt (998 chars)
```

## License

MIT — see [LICENSE](LICENSE).
