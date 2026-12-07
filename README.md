# Gado-Gado Warteg — One Perfect Dish

[![make.fun · u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/kiko719/one-line-gado-gado/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/kiko719/one-line-gado-gado/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

Entry for [One Perfect Dish: The Indonesian Recipe Bounty](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3) on make.fun.

## The dish

Gado-Gado Warteg — crisp blanched vegetables, fried tofu and tempeh, soft lontong rice cakes and a hard-boiled egg under a warm peanut sauce pounded coarse in a cobek and never blended smooth. 4 servings, 45 minutes, no special equipment. The angle: warteg-stall identity — the crunch of the coarse-pounded sauce is the hook. Board check live 7 Des 2026 (1,656 titles): 5 gado-gado entries, all plain or Betawi; zero "warteg", zero "tumbuk" titles. Rendang (245) and soto (187) crowd the board; this is the only warteg-angled gado-gado.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It prints the full recipe to stdout and, when `$MAKEFUN_OUTPUT_DIR` is set, writes the same text to `entry.txt` there. Output is fixed text, so every run is identical.

## Judge

A judge model compares recipes two at a time, weighing clarity, authenticity, and how badly reading the recipe makes someone want to cook the dish. This entry is built for that: every ingredient carries an amount, every step carries a time or a visual cue, and the sauce is tuned by taste (sweet first, then salty, sour edge, slow warmth).

## Revision history

- **v1 — Gado-Gado Jakarta (970 chars):** Mola re-review 7 Des 07:54 WIB — (1) YA, (2) TIDAK (5 judul gado-gado di board, judul sama persis dengan klaster), (3) YA, (4) BELUM YA. Jangan submit.
- **v2 — Gado-Gado Warteg (985 chars):** pembeda nyata — judul + baris pertama di-angle warteg, saus tumbuk kasar di cobek, tidak pernah diblender. Unik di board (0 warteg / 0 tumbuk dari 1.656 judul). Menunggu re-review poin (2)+(4).

## Local test

- `python3 main.py` exits 0; two runs produce byte-identical output (deterministic).
- With `MAKEFUN_OUTPUT_DIR` set, `entry.txt` matches stdout exactly (991 bytes, 985 characters — inside the competition's 1–1000 character gate).
