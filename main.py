#!/usr/bin/env python3
"""Write a DIY candle recipe to /output/entry.txt.

An original inspired-by blend from the public notes only,
under 1000 characters, amounts that add up to one pourable jar.
"""

import os

RECIPE = """Kitchen Candle: mahogany-teakwood inspired-by, one 200 g jar
Wax: 176 g soy-coconut wax. Fragrance 24 g total (12% load): rich mahogany 9 g, black teakwood 8 g, dark oak 4 g, frosted lavender 3 g. Wick: one CD-12 (or ECO-8) cotton wick, centred and held straight.
Melt wax to 75 C in a double boiler. Off the heat, cool to 65 C, stir in fragrance slowly for 2 minutes so it binds instead of pooling. Pour at 57 C into a warmed jar; tap sides to release bubbles. Leave undisturbed 24 hours, trim wick to 6 mm.
Cure 10-14 days, lid on, before first burn: the woods deepen and the lavender stops smelling soapy. First burn: let the melt pool reach the jar edge (about 2 hours) to prevent tunnelling.
Burn safety: never leave a lit candle unattended, keep away from drafts, curtains and pets, and stop using it when 10 mm of wax remains."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
