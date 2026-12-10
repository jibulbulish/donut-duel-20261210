"""Entry for make.fun competition
u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7:
"Donut Duel: Recipes Go Head to Head".

Writes one complete donut recipe (English, at most 1000 characters):
ingredients in exact amounts, a step by step method with times and
temperatures, and a topping/glaze, written so a beginner can cook
from it.

Standard library only. No network, no reads outside this repository.
"""

import os

RECIPE = (
    "Brown-Butter Vanilla-Glazed Donuts \u2014 makes 12.\n"
    "\n"
    "Dough: 500 g bread flour, 60 g sugar, 7 g instant yeast, 10 g salt, "
    "2 eggs, 250 ml warm milk (40\u00b0C), 60 g brown butter, 1 tsp vanilla.\n"
    "Glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla, pinch of salt.\n"
    "\n"
    "1. Whisk flour, sugar, yeast and salt in a bowl.\n"
    "2. Add eggs, milk, vanilla and butter; knead 8 minutes until smooth "
    "and elastic.\n"
    "3. Cover and rise 1 hour in a warm place until doubled.\n"
    "4. Roll dough 1 cm thick; cut 12 rings with an 8 cm cutter and a "
    "3 cm hole.\n"
    "5. Rest rings 30 minutes until puffy.\n"
    "6. Fry 3 at a time in 5 cm oil at 175\u00b0C, 1 minute per side, until "
    "golden; drain on paper towels.\n"
    "7. Whisk glaze until smooth; dip the tops of warm donuts and set "
    "10 minutes."
)


MAX_CHARS = 1000  # competition gate: one recipe, 1-1000 characters


def main() -> None:
    assert 1 <= len(RECIPE) <= MAX_CHARS, f"recipe is {len(RECIPE)} chars, gate is 1-{MAX_CHARS}"
    assert RECIPE.strip(), "recipe must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
