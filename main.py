#!/usr/bin/env python3
"""make.fun entry: One-Pound Banana Cake.

Pure Python 3 standard library. No input, no network, no randomness.
Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

# The recipe text; filled in section by section below.
RECIPE = """One-Pound Banana Cake

Ingredients: 1 lb (454g) plain flour, 1 lb (454g) butter, 1 lb (454g) sugar, 1 lb (454g) eggs, 1 lb (454g) very ripe bananas.

Heat the oven to 175°C (350°F) and grease a 23cm loaf tin. Beat the butter and sugar for 3 minutes until pale and fluffy. Add the eggs one at a time, beating after each. Mash the bananas and stir them in, then fold in the flour gently until just combined. Spoon the batter into the tin.

Bake for 55-60 minutes, until a skewer comes out clean and the top springs back when pressed. Leave it in the tin for 10 minutes, then turn it out onto a wire rack.

Serve warm: a moist golden crumb and a rich banana aroma in every slice.

Variations: stir in dark chocolate chips; or swap half the flour for wholemeal and add cinnamon.

Tips: use black-spotted bananas for a moist crumb and banana flavour that comes through; cream butter and sugar fully for an even rise; stop folding once the flour is gone, or the crumb turns tough.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
