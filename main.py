#!/usr/bin/env python3
"""Gado-Gado Jakarta: one perfect Indonesian dish.

Prints a complete, cookable recipe for 4 servings: the dish, every
ingredient with its amount, and steps a home cook can follow. The output
is fixed text, so every run prints exactly the same recipe.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 1000 characters, so this recipe is written tight: 970 characters
including the trailing newline.

Run: python3 main.py
"""

import os

RECIPE = """GADO-GADO JAKARTA — serves 4, 45 min
Crisp vegetables, tofu, tempeh, lontong, egg, peanut sauce — sweet, salty, sour, hot.

INGREDIENTS
- 2 potatoes, cubed; 200 g cabbage; 150 g long beans, 5 cm; 2 carrots; 200 g bean sprouts; 200 g tofu; 150 g tempeh; 4 eggs; 2 lontong
- Sauce: 250 g roasted peanuts; 3 red chillies; 2 garlic; 2 tbsp palm sugar; 1 tsp salt; 1 tbsp tamarind water; 1 tbsp kecap manis; 300 ml warm water
- 2 limes, wedged; 2 tbsp fried shallots; kerupuk

METHOD
1. Boil potatoes 12 min; add eggs for the last 10 min; cool, peel, halve.
2. Blanch long beans, carrots 2 min, cabbage 1 min, sprouts 30 sec; rinse cold.
3. Fry tofu golden 4 min; tempeh crisp, 3 min a side.
4. Pound peanuts, chillies, garlic coarse; stir in sugar, salt, tamarind, kecap, water till ribbon-thick. Sweet, salty, sour, slow heat.
5. Ring lontong; pile vegetables; add tofu, tempeh, eggs; ladle sauce over.
6. Scatter shallots, lime, kerupuk; serve at once. Squeeze, mix, eat.
"""


def main() -> int:
    print(RECIPE, end="")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
