#!/usr/bin/env python3
"""Donut Duel entry: writes one complete 1 kg high-protein donut recipe
to /output/entry.txt (992 characters, inside the 1-1000 gate)."""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS

DOUGH: 1000g high-protein flour, 12g instant yeast, 100g sugar, 18g salt, 3 eggs (150g), 450g warm milk (40C), 80g soft butter, 1 tsp vanilla.

1. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; rest 10 min so the strong flour hydrates.
2. Knead 8-10 min until smooth (windowpane). Work in butter; knead 3 min more.
3. Cover; rise 60-75 min at 24-26C until doubled.
4. Roll 1.5cm thick, cut 8cm rings; proof on floured trays 30-40 min until puffy (poke: springs back slowly).
5. Fry at 175C, 60-90 sec a side, 3-4 at a time, till golden. Drain on a rack.

TOPPINGS: (a) Vanilla glaze: 150g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm donuts. (b) Cinnamon sugar: toss hot donuts in 40g melted butter, then 100g sugar + 2 tsp cinnamon.

TIPS: 1) Hold oil at 175C - cooler soaks in greasy, hotter burns outside, raw inside. 2) Never over-proof: collapsed donuts fry flat and greasy. 3) Drain on a rack, not paper, to keep the crust crisp and crumb soft."""


def main() -> None:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if base:
        out_path = base.rstrip("/") + "/entry.txt"
    else:
        out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {out_path}")


if __name__ == "__main__":
    main()
