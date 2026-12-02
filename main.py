#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

ENTRY = "UPGRADED FRIED RICE (serves 2). Sauce: 2 tbsp light soy, 1 tbsp dark soy, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp white pepper, mixed. Prep: 3 cups cold day-old rice, grains separated; 2 eggs beaten; 150 g char siu or prawns; 1 cup thawed peas and carrot; 4 spring onions, whites and greens split; 3 garlic cloves, minced; 1 tbsp grated ginger; 2 tbsp oil; butter. 1) Wok smoking hot, 1 tbsp oil: scramble eggs 30 sec, out while soft. 2) Sear protein 2 min on high, out. 3) 1 tbsp oil: garlic, ginger, onion whites, 30 sec till fragrant. 4) Rice in, toss 3-4 min on max heat, then press flat and char 30 sec for smoky wok hei. 5) Sauce down the hot wok wall (it must sizzle), toss 1 min. 6) Egg, protein, peas and carrot back in, toss 1 min. 7) Greens and butter; serve. Variations: kimchi + mozzarella; curry powder, raisins, cashews. Tips: day-old dry rice only (fresh rice clumps); never crowd the wok — grains must fry, not stew; sauce on hot metal, not rice, for char without sogginess."


def main():
    # The gate accepts 1 to 1000 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-1000")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
