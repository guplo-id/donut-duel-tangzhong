"""Donut Duel entry.

Writes one complete donut recipe (<=1000 chars) to /output/entry.txt.
Named technique: the tangzhong method -- a cooked flour paste folded
into the dough, which keeps fried donuts pillowy for a full day --
finished with brown butter in the dough and a salted gula melaka
(palm sugar) coconut glaze.
"""

import os

TITLE = "Brown-Butter Tangzhong Donuts, Salted Gula Melaka Glaze (makes 12)"
LINES = [
    TITLE,
    "Tangzhong: whisk 25g bread flour + 125ml milk in a pan; cook, stirring, "
    "to 65C until a thick paste forms; cool 10 min.",
    "Dough: 375g bread flour, 50g sugar, 7g instant yeast, 5g salt, 1 egg, "
    "120ml warm milk, all the tangzhong, 60g brown butter (melted till nutty, cooled).",
    "Knead 10 min until smooth and stretchy (a pinched piece stretches thin "
    "without tearing). Cover; rise 1 hour until doubled.",
    "Roll 1.5cm thick, cut 8cm rings (re-roll scraps once). Rest on a floured "
    "tray 30 min until puffy.",
    "Fry in neutral oil 5cm deep at 175C, 60-90 seconds per side, deep golden; drain on "
    "a rack. Use a thermometer and keep water away from the hot oil.",
    "Glaze: simmer 100g gula melaka (palm sugar) + 60ml coconut milk + a pinch "
    "of salt for 2 min until syrupy. Dip warm donuts; set 10 min.",
    "The tangzhong keeps them soft tomorrow; they are best warm, the glaze "
    "still shining.",
]
RECIPE = "\n".join(LINES)


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)
    print(f"({len(RECIPE)} characters -> {path})")


if __name__ == "__main__":
    main()
