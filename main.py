#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes a single concrete Indonesian recipe — Beef Rendang from
West Sumatra — to /output/entry.txt. Output is fully deterministic:
the same bytes on every run.
"""

import os

RECIPE = """RENDANG DAGING \u2014 Beef Rendang, West Sumatra (serves 4)

Beef slow-braised in spiced coconut milk until dark and caramelised; it falls apart at a touch, and lemongrass, galangal and toasted coconut fill the house.

Ingredients
- 800 g beef chuck, cubed
- 400 ml coconut milk; 3 tbsp oil
- Paste, blended: 6 shallots, 4 garlic, 3 chillies, 2 cm ginger, 3 cm galangal, 2 lemongrass, 1 tsp turmeric
- 2 bay leaves, 3 lime leaves, 1 cinnamon stick, 1 tbsp palm sugar, 1 tsp salt
- 2 tbsp toasted coconut (kerisik)

Method
1. Fry the paste in the oil over medium heat, 5 minutes, until fragrant and oil separates.
2. Add beef, coconut milk, leaves, cinnamon, sugar, salt. Boil gently, then simmer on the lowest heat.
3. Cook uncovered 2.5-3 hours, stirring every 15 minutes, until the sauce darkens and clings. Done when it shreds with a fork and dark oil glistens.
4. Stir in the kerisik, cook 10 minutes more, rest 10 minutes. Serve with steamed rice.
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
