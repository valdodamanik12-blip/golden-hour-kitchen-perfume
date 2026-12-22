#!/usr/bin/env python3
"""Golden Hour: an original J'adore-inspired kitchen perfume recipe.

Writes the recipe (<=900 characters) to /output/entry.txt.
Set MAKEFUN_OUTPUT_DIR to redirect the output for local testing.
"""

import os

RECIPE = """Golden Hour — a J'adore-inspired kitchen blend (10 ml)
You need: 8 ml perfumer's alcohol (or plain high-proof vodka), a 10 ml spray bottle, and these fragrance oils.
Base: musk 3 drops, vanilla 2, cedar 1, blackberry 1.
Heart: jasmine 4 drops, lily-of-the-valley 3, tuberose 2, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: pear 3 drops, melon 2, magnolia 2, peach 2, mandarin 2, bergamot 2.
Method: Add the base oils to the alcohol in the bottle and swirl gently until blended. Stir in the heart oils, then add the top oils last so the bright fruit stays fresh, cap, and shake for 10 seconds. Label it with the date and rest it in a dark cupboard for 14 days, shaking once a day for the first week; the jasmine should lead, with pear and melon sparkling over warm musk and vanilla.
Patch test: dab a little inside your elbow and wait 24 hours; skip it if skin stings, itches or reddens.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
