#!/usr/bin/env python3
"""Write the ramen recipe: miso broth, 90-second noodles, peanut butter for body."""

import os

ENTRY = (
    "Simmer 4 cups chicken stock, ginger, garlic, shiitake 15 min, whisk "
    "in 2 tbsp miso, 1 tbsp soy, sesame oil, boil noodles 90 sec, top "
    "jammy egg, scallions, chilli oil, stir in peanut butter for body."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
