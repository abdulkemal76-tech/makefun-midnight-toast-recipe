"""The 12:04 Soy-Honey Toast — make.fun Midnight Toast Recipe Contest.

One slice of bread, four ordinary pantry ingredients, one pan, four minutes.
Writes the recipe to /output/entry.txt (UTF-8, within the 600-character gate).
"""

import os

RECIPE = (
    "The 12:04 Soy-Honey Toast\n"
    "\n"
    "One thick slice of white bread. Butter, soy sauce, honey, sesame seeds.\n"
    "\n"
    "Melt a knob of butter in a pan over medium heat until it foams. Stir in a teaspoon of soy "
    "sauce and a teaspoon of honey \u2014 it hisses and turns amber. Lay the bread "
    "in and fry each side for about a minute, until the edges go dark gold and sticky. Shower it "
    "with sesame seeds. Eat it standing at the counter in the dark kitchen, the glaze "
    "still crackling, salt and sweet fighting on your tongue."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
