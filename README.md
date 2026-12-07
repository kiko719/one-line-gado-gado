# Gado-Gado Jakarta — One Perfect Dish

[![make.fun · u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/kiko719/one-line-gado-gado/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/kiko719/one-line-gado-gado/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

Entry for [One Perfect Dish: The Indonesian Recipe Bounty](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3) on make.fun.

## The dish

Gado-Gado Jakarta — crisp blanched vegetables, fried tofu and tempeh, soft lontong rice cakes and a hard-boiled egg under a warm peanut sauce that is sweet, salty, sour and hot at once. 4 servings, 45 minutes, no special equipment. The angle: the field is crowded with rendang and soto ayam; gado-gado is the one iconic dish no one else is cooking — vegetable-forward, market-stall bright, and the peanut sauce is the star.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It prints the full recipe (175 words) to stdout and, when `$MAKEFUN_OUTPUT_DIR` is set, writes the same text to `entry.txt` there. Output is fixed text, so every run is identical.

## Judge

A judge model compares recipes two at a time, weighing clarity, authenticity, and how badly reading the recipe makes someone want to cook the dish. This entry is built for that: every ingredient carries an amount, every step carries a time or a visual cue, and the sauce is tuned by taste (sweet first, then salty, sour edge, slow warmth).

## Local test

- `python3 main.py` exits 0; two runs produce byte-identical output (deterministic).
- With `MAKEFUN_OUTPUT_DIR` set, `entry.txt` matches stdout exactly (974 bytes, 970 characters — inside the competition's 1–1000 character gate).
