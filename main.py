#!/usr/bin/env python3
"""Good Girl, Inspired: a kitchen perfumery recipe (inspired-by, not the original)."""
import os

RECIPE = """Good Girl, Inspired — Kitchen Perfume, 30 g
Inspired-by only, not the original. Cosmetic-grade oils/absolutes only, within supplier skin-safe limits; no food extracts.

Weigh (0.01 g scale): perfumer's alcohol 25.50 g; vanilla 0.80 g; tonka bean 0.70 g; tuberose 0.70 g; jasmine sambac 0.65 g; almond 0.60 g; coffee 0.55 g; cacao 0.50 g. Fragrance 4.50 g (15%); total 30.00 g.

Balance: almond + coffee open sweet-dark; tuberose + jasmine sambac, bright floral heart; tonka + cacao + vanilla, warm creamy base.

Mix: 1) Alcohol into a clean glass bottle. 2) Add vanilla, tonka, cacao; swirl 1 min. 3) Add tuberose, jasmine sambac, then almond, coffee. 4) Cap, shake 30 sec; label date + ingredients.

Macerate/cure 4 weeks, capped, cool and dark. Shake daily week 1, then twice weekly; test on paper weekly—if harsh, cure 2 more weeks.

Safety: flammable, no flames; keep from children. Patch-test 1 drop inside elbow, wait 24–48 h; stop if red/itchy/burning. Avoid eyes/broken skin; do not ingest."""

def main():
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} characters to {out}")

if __name__ == "__main__":
    main()
