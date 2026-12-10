"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt.

The recipe is a brown-butter cinnamon donut: exact amounts, a step-by-step
method with times and temperatures, and a glaze, written for a beginner.
The program is deterministic: same input, same output, every run.
"""

import os

RECIPE = """Brown-Butter Cinnamon Donuts (makes 12)

Dough: 320 g bread flour, 50 g caster sugar, 7 g instant yeast, 5 g fine salt, 180 ml warm whole milk (40°C), 1 large egg, 40 g soft unsalted butter, 1 tsp vanilla extract.
Glaze: 30 g brown butter, 120 g icing sugar, 2 tbsp milk, 1/2 tsp vanilla, pinch of salt; 2 tbsp cinnamon sugar to dust.

1. Whisk flour, sugar, yeast and salt. Add milk, egg and vanilla; knead 8 minutes until smooth.
2. Knead in butter, 2 minutes, until glossy. Cover; prove 60 minutes at warm room temp until doubled.
3. Roll to 1 cm thick. Cut 12 rings (8 cm cutter, 3 cm hole). Rest 30 minutes until puffy.
4. Heat oil to 175°C. Fry 3 at a time, 60-75 seconds a side, until deep golden. If a test piece browns in under 45 seconds, lower the heat. Drain on paper; cool 5 minutes.
5. Whisk glaze until smooth. Dip each donut top, let set 10 minutes, dust with cinnamon sugar.

Soft inside, crisp outside, nutty brown-butter shine."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
