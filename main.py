#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes a single complete omelette recipe as plain text to
/output/entry.txt. The recipe gives exact amounts, step-by-step
cooking with times and heat, two variation ideas, and three tips
for an omelette that stays fluffy and golden and never rubbery.
"""

import os

RECIPE = """One Perfect Omelette

3 large eggs, 1 tbsp butter, a pinch of salt, black pepper,
2 tbsp grated cheddar, 1 tbsp chopped chives.

1. Beat the eggs with salt and pepper for 20 seconds, just
until blended.
2. Melt the butter in a 20 cm non-stick pan over medium-low
heat for 1 minute, until foaming.
3. Pour in the eggs. Stir gently for 30 seconds, then leave
to set for 45 seconds.
4. Scatter the cheddar and chives over one half. Cook 30
seconds more.
5. Fold, slide onto a warm plate and rest 30 seconds.

Variations: Mushroom-Swiss: saute 4 sliced mushrooms in the
butter for 2 minutes first, use Swiss instead of cheddar, plus
thyme. Tomato-herb: fold in 3 halved cherry tomatoes,
torn basil and crumbled feta instead of cheddar.

Tips: 1) Do not overbeat: frothy eggs collapse and turn
rubbery. 2) Keep the heat medium-low, so the outside does
not brown before the inside sets. 3) Take it off the heat
while the top still glistens; carryover heat finishes it
golden and soft, never dry."""

def main():
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} characters)")

if __name__ == "__main__":
    main()
