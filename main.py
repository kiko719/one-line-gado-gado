#!/usr/bin/env python3
"""Gado-Gado Jakarta: one perfect Indonesian dish.

Prints a complete, cookable recipe for 4 servings: the dish, every
ingredient with its amount, and steps a home cook can follow. The output
is fixed text, so every run prints exactly the same recipe.

Run: python3 main.py
"""

import os

RECIPE = """GADO-GADO JAKARTA
The one dish that turns a market basket into a feast
4 servings | 45 minutes | no special equipment

WHY THIS DISH
Gado-gado is Indonesia's great equalizer: crisp vegetables, fried tofu
and tempeh, soft lontong rice cakes and a hard-boiled egg, all drowned
in a warm peanut sauce that is sweet, salty, sour and hot at once.
Every bite is different, and every bite works. It is the dish Jakarta
street vendors have perfected over generations, and it takes less than
an hour in a home kitchen.

INGREDIENTS

Vegetables & protein
- 2 medium potatoes (about 300 g), peeled, cut into bite-size cubes
- 200 g cabbage, cut into wide ribbons
- 150 g long beans, cut into 5 cm lengths
- 2 carrots (about 200 g), peeled, sliced into thin coins
- 200 g bean sprouts, rinsed
- 200 g firm tofu, cut into 2 cm cubes
- 150 g tempeh, sliced 1 cm thick
- 4 eggs
- 2 lontong (compressed rice cakes), sliced into rounds
  (or 400 g cooked rice, pressed firm and cooled)

Peanut sauce
- 250 g roasted peanuts, skins rubbed off
- 3 red chillies, deseeded for mild heat, kept whole for hot
- 2 cloves garlic
- 2 tablespoons palm sugar, shaved
- 1 teaspoon salt
- 1 tablespoon tamarind water (1 teaspoon tamarind paste in 2 tablespoons warm water)
- 1 tablespoon sweet soy sauce (kecap manis)
- 300 ml warm water

To finish
- 2 limes, cut into wedges
- 2 tablespoons fried shallots
- A handful of prawn crackers (kerupuk)

METHOD

1. Boil the potatoes and the eggs. Put the potatoes in a pot of cold
   salted water and bring to a boil; cook 12 minutes until just tender,
   then lift out with a slotted spoon. Lower the eggs into the same
   boiling water and cook 10 minutes, then cool in cold water, peel,
   and halve lengthwise.

2. Blanch the vegetables in the same pot, one kind at a time, so each
   stays bright and crisp: long beans 2 minutes, carrots 2 minutes,
   cabbage 1 minute, bean sprouts 30 seconds. Lift each out into a
   colander and rinse under cold water to stop the cooking.

3. Fry the tofu and tempeh. Heat 3 tablespoons of oil in a pan over
   medium-high heat. Fry the tofu cubes until golden on all sides,
   about 4 minutes; set aside. Fry the tempeh slices until crisp at
   the edges, about 3 minutes per side; set aside.

4. Make the peanut sauce. Pound or blend the peanuts, chillies and
   garlic into a coarse paste — it should keep some texture, never
   turn to butter. Tip into a bowl and stir in the palm sugar, salt,
   tamarind water and sweet soy sauce. Add the warm water a little at
   a time until the sauce pours in a thick ribbon and coats a spoon.
   Taste it: it should be sweet first, then salty, with a sour edge
   and a slow warmth at the back. Add a pinch more sugar or a squeeze
   of lime to balance it.

5. Assemble. Arrange the lontong rounds in a wide ring on a platter.
   Pile the vegetables in separate mounds — potatoes, cabbage, long
   beans, carrots, bean sprouts — so the plate looks like a market
   stall. Tuck in the tofu, tempeh and halved eggs. Ladle the warm
   peanut sauce generously over everything.

6. Finish and serve. Scatter the fried shallots over the top, tuck
   the lime wedges and crackers around the edge, and serve at once,
   while the sauce is still warm and the vegetables are still crisp.
   Each person squeezes lime over their own plate and mixes as they eat.

COOK'S NOTES
- Do not overcook the vegetables: gado-gado lives on crunch against
  the soft lontong and the creamy sauce.
- The sauce thickens as it cools; loosen it with a spoonful of warm
  water, never with cold. It also keeps well: make it a day ahead and
  refrigerate, then warm it gently and loosen with warm water before serving.
- For a Jakarta street-stall finish, add a spoonful of the peanut
  sauce to the plate first, then the vegetables on top, so the sauce
  clings to every piece.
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
