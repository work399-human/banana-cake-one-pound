#!/usr/bin/env python3
"""make.fun banana cake entry: write the one-pound banana cake recipe.

Pure Python 3 standard library. Writes the recipe text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the text is fixed, no input, no network, no randomness.
"""

import os

# The recipe text itself lives in RECIPE, filled in below.
RECIPE = """One-Pound Banana Cake

1 lb (454g) plain flour, 1 lb (454g) butter, 1 lb (454g) sugar, 1 lb (454g) eggs, 1 lb (454g) very ripe bananas.

Heat oven to 175°C (350°F). Grease a 23cm loaf tin and line it. Beat the soft butter with the sugar for 3 minutes until pale and fluffy. Beat in the eggs one at a time. Mash the bananas with a fork and stir them in. Fold in the flour gently until just combined, then spoon into the tin.

Bake 55-60 minutes at 175°C (350°F) until a skewer comes out clean and the top springs back when pressed. Cool 10 minutes in the tin, then turn out onto a rack.

Serve warm: a moist golden crumb with a deep banana aroma.

Variations: fold in 100g dark chocolate chips; or swap half the flour for wholemeal and add a pinch of cinnamon.

Tips: use black-spotted bananas for a moist crumb and a banana flavour that comes through; cream butter and sugar fully so the cake rises evenly; stop folding the moment the flour disappears, or the crumb turns tough.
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
