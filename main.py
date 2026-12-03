"""One Pound, One Perfect Banana Cake — make.fun bounty entry.

One complete classic banana cake recipe built on one pound each of
flour, butter, sugar, eggs and very ripe bananas, every amount repeated
in grams, with mixing and baking steps (times and temperatures), two
variation ideas, and three fail-proof tips for a moist crumb, an even
rise and a banana flavour that comes through.

Run it with MAKEFUN_OUTPUT_DIR set; the program writes the recipe to
/output/entry.txt (992 characters, inside the 1-1000 gate). One pound is
453.592 g; the recipe rounds each pound to 454 g, so the five core
ingredients weigh the same in grams as they do in pounds.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

BATTER: 1 lb (454 g) plain flour, 1 lb (454 g) soft butter, 1 lb (454 g) caster sugar, 1 lb (454 g) very ripe bananas (about 4, mashed), 1 lb (454 g) eggs (about 8, beaten). Plus 2 tsp baking powder, 1 tsp vanilla, pinch of salt.

MIX: Oven 180C (160C fan). Butter and line a 23 cm tin. Cream butter and sugar 4 min until pale. Beat in eggs a little at a time, then vanilla and bananas. Fold in flour, baking powder and salt in two goes; stop when no flour shows.

BAKE: Pour in, level, bake 55-65 min at 180C until a skewer comes out clean. Cool 15 min in the tin, then turn out.

VARIATIONS: (1) Brown butter: brown it first, cool, then cream - deep toffee notes. (2) Walnut crumble: scatter 60 g walnuts + 40 g brown sugar on top before baking.

3 TIPS: (1) Bananas must be black-spotted - under-ripe fruit gives no flavour. (2) Weigh the eggs: 454 g matters more than the count. (3) Never over-mix after the flour goes in - it toughens the crumb and sinks the rise."""


def main() -> None:
    """Write the recipe to entry.txt under the output dir."""
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, outside 1-1000"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "entry.txt is not byte-identical"
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
