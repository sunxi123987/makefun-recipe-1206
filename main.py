#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes a single concrete Indonesian recipe — Soto Ayam Lamongan,
golden turmeric chicken soup from East Java — to /output/entry.txt.
Output is fully deterministic: the same bytes on every run.
"""

import os

RECIPE = """SOTO AYAM \u2014 Golden Chicken Soup, Lamongan (serves 4)

Chicken poached in golden, lemongrass-scented broth, shredded over rice noodles, topped with bean sprouts, a jammy egg and crisp shallots. Warm, citrusy, hot; lime wakes it up.

Ingredients
- 1 chicken (1.4 kg); 2 litres water
- Paste, pounded: 6 shallots, 4 garlic, 3 cm turmeric, 2 cm ginger, 3 candlenuts, 1 tsp coriander
- 2 lemongrass, bruised; 4 lime leaves; 1 tbsp oil; 1 tsp salt
- To serve: 150 g rice vermicelli, 100 g bean sprouts, 2 eggs, fried shallots, lime, sambal, krupuk

Method
1. Simmer chicken with leaves and lemongrass in the water, 40 minutes, until meat falls off bone. Lift out; shred.
2. Fry paste in the oil, 5 minutes, until dark and nutty; stir into broth, season \u2014 bright, salty, warmly spiced.
3. Soak vermicelli in hot water 5 minutes; drain. Boil eggs 7 minutes; halve.
4. Divide noodles, chicken, sprouts between bowls; ladle over steaming broth. Top with egg, shallots, krupuk; lime and sambal alongside.
"""


def main() -> None:
    # Competition gate: the entry must be 1-1000 characters.
    assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} outside 1-1000"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
