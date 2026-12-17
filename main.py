#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes the DIY perfume recipe to /output/entry.txt.
Original inspired-by blend from Libre's public notes, not the
proprietary formula. Formula check: top 1.00 g + heart 0.90 g +
base 1.10 g = 3.00 g fragrance; + 12.00 g alcohol = 15.00 g total,
a 20% eau de parfum in one small bottle. Lavender totals 0.75 g
across top and heart, the spine of the scent.
"""

import os

ENTRY = """Libre-Inspired Perfume — one 15 g bottle (original inspired-by, not the proprietary formula)
Need: 0.01 g scale, 20 mL spray bottle.
Top: lavender 0.45 g, mandarin 0.30 g, blackcurrant bud absolute 0.10 g, petitgrain 0.15 g.
Heart: lavender 0.30 g, orange blossom absolute 0.40 g, jasmine absolute 0.20 g.
Base: musk 0.45 g, vanilla absolute 0.25 g, cedar 0.25 g, ambergris accord (ambroxan) 0.15 g.
Perfumer's alcohol 12.00 g; total 15.00 g (20% eau de parfum).
1) Bottle on the scale; weigh base, heart, then top, taring between each. 2) Add the alcohol, cap, shake 30 seconds. 3) Macerate 3 weeks cool and dark, shaking gently every few days; strip-test at week 2, wear from week 3.
Safety: patch-test one spray inside your elbow; wait 24 hours before wearing, stop if it itches or reddens."""

GRAMS = [0.45, 0.30, 0.10, 0.15, 0.30, 0.40, 0.20, 0.45, 0.25, 0.25, 0.15, 12.00]


def main() -> None:
    assert abs(sum(GRAMS) - 15.00) < 1e-9, f"grams must total 15.00, got {sum(GRAMS)}"
    assert 1 <= len(ENTRY) <= 800, f"entry must be 1-800 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars, {sum(GRAMS):.2f} g total)")


if __name__ == "__main__":
    main()
