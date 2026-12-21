#!/usr/bin/env python3
"""Good Girl, Inspired: a kitchen perfumery recipe.

Writes one short DIY recipe (<=1000 characters) for a 30 g
inspired-by eau de parfum built only on the public notes of
Carolina Herrera Good Girl: almond, coffee, tuberose, jasmine
sambac, tonka bean, cacao and vanilla.
"""
import os

RECIPE = """Good Girl, Inspired \u2014 Stiletto in a Jam Jar (30 g EDP, ~17%)
Weigh on a 0.1 g scale into a clean glass bottle:
Top: bitter almond accord (10% benzaldehyde dilution) 0.3 g; coffee CO2 extract 0.6 g.
Heart: tuberose absolute 0.7 g; jasmine sambac absolute 0.8 g.
Base: tonka bean absolute 0.9 g; cacao absolute 0.6 g; vanilla absolute 1.1 g.
Add perfumer's alcohol (190-proof ethanol) 25.0 g. Total 30.0 g.
Mix: base first, then heart, then top; warm capped bottle in hands 2 min if thick, shake 1 min until clear. Label + date.
Macerate: store dark and cool 3 weeks; shake daily week 1, then weekly. Rest 48 hours, decant through a coffee filter if sediment forms, bottle, cure 1 more week before wearing.
Patch test first: 1 drop inside elbow, wait 24 hours; skip if red or itchy. Use only the pre-diluted almond accord, never neat bitter almond oil. Flammable \u2014 no flame, eyes, broken skin, children; never drink. Inspired by, not the original.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
