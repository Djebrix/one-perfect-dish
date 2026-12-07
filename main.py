# SPDX-License-Identifier: MIT
"""One Perfect Dish: The Indonesian Recipe Bounty entry.

Writes one concrete Indonesian recipe, amounts and steps included,
to entry.txt inside $ENTRY_OUTPUT_DIR (default /output).
Stdlib only, no network, deterministic.
"""

import os

RECIPE = """AYAM BAKAR TALIWANG (Lombok, serves 4)
Smoky, fiery, sweet-sour: charred chilli and toasted shrimp paste over coconut-shell coals, chicken so tender it falls off the bone.

Ingredients: 1 whole chicken (about 1.2 kg), butterflied; 8 red chillies; 6 shallots; 4 garlic cloves; 2 cm kencur; 1 tsp shrimp paste (terasi), toasted; 2 tbsp palm sugar; 3 tbsp kecap manis (sweet soy sauce); 2 tbsp tamarind water; 1 tsp salt; 2 tbsp oil; lime wedges and steamed rice to serve.

1. Pound chillies, shallots, garlic, kencur and terasi to a rough paste.
2. Fry the paste in oil over medium heat for 3 minutes until fragrant, then stir in palm sugar, kecap manis, tamarind water and salt.
3. Rub the chicken all over with the paste, cover and marinate 1 hour.
4. Grill over medium-hot charcoal, 10 minutes a side, brushing with leftover paste, until charred at the edges and the juices run clear.
5. Rest 5 minutes, slice, and serve with lime wedges and hot rice."""

assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
assert RECIPE.strip(), "recipe must not be only whitespace"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
