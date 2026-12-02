"""The 12:04 Soy-Honey Toast - a make.fun bounty entry.

One slice of bread, four ordinary pantry ingredients, one pan, four minutes.
Writes the recipe to /output/entry.txt (UTF-8, within the 600-character gate).
Python 3.13, standard library only.
"""

import os

RECIPE = """The 12:04 Soy-Honey Toast

One thick slice of white bread. Butter, soy sauce, honey, sesame seeds - that is all.

Melt a knob of butter in a pan over medium heat until it foams. Stir in a teaspoon of soy sauce and a teaspoon of honey - it hisses and turns amber. Lay the bread in and fry each side for about a minute, until the edges go dark gold and sticky. Shower it with sesame seeds while the glaze is still wet, so they stick. Eat it standing at the counter in the dark kitchen, the glaze still crackling, salt and sweet fighting on your tongue."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
