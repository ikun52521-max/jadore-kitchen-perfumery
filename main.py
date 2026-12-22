"""Golden Hour at the Kitchen Table.

An original DIY perfume recipe inspired by the public notes of J'adore,
written for one small 10 mL spray bottle. Running this program writes the
recipe text to /output/entry.txt.
"""

import os

RECIPE = """Golden Hour at the Kitchen Table — an original inspired-by blend, not J'adore's proprietary formula. One 10 mL spray bottle.

Base: musk 6 drops, vanilla 4, cedar 3, blackberry 2.
Heart: jasmine 8, lily-of-the-valley 5, tuberose 4, freesia 4, rose 5, orchid 2, plum 3, violet 3.
Top: pear 5, melon 3, magnolia 4, peach 4, mandarin 5, bergamot 4.

Mixing: pour 7 mL perfumer's alcohol (or high-proof vodka) into a clean glass bottle; add base drops first, then heart, swirling after each layer. Add top drops last, cap, shake 10 seconds, top up to 10 mL with alcohol. Rest 2 weeks in a cool dark cupboard, shaking daily to macerate.

Musk and vanilla hold the white-flower heart while pear, peach and citrus sparkle first, so it wears bright, then soft and warm.

Patch test: dab inside your elbow, wait 24 hours; skip if skin reddens or itches, and keep away from eyes and broken skin.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
