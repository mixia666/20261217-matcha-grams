"""The Perfect Iced Matcha Latte in Grams (at most 500 characters).

Ratios: matcha:water 1:10 for a smooth, lump-free paste; milk about
4.5x the matcha water so the green stays vivid over ice; sweetener
at twice the matcha weight balances bitterness without masking it.
408 characters, inside the 500-character gate. The spoon layering
keeps the first sip milky and the last one green.
"""

import os

RECIPE = (
    "Iced matcha latte (grams): sift 4g ceremonial matcha into a bowl, "
    "add 40g water at 75C and whisk in a fast M shape for 20 seconds until "
    "glossy and foamy. Stir in 8g honey. Fill a glass with 120g ice, pour "
    "in 180g cold milk, then slowly pour the matcha over the back of a spoon "
    "so it layers green on white. Tip: keep matcha:water at 1:10 and never "
    "use boiling water — hotter than 80C turns it bitter and dull."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 500, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
