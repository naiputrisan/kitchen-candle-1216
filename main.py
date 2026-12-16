"""Kitchen Candle: original inspired-by Mahogany Teakwood DIY recipe.

Built only from public notes (rich mahogany, black teakwood, dark oak,
frosted lavender). This is an original home blend, not a proprietary formula.
"""
import os

ENTRY = """Mahogany Teakwood-Inspired Kitchen Candle (original home blend)

For one 200 g candle in a 70 mm jar: 184 g soy-coconut wax + 16 g fragrance
oil (8% of the 200 g fill) = 200 g total. Blend the 16 g oil as: 6 g rich
mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender.
Wick: one pre-tabbed CD-12 cotton wick (about 1 g), sized for a 70 mm jar.

1. Stick the wick to the jar centre. Melt wax in a double boiler to 75C;
never melt over direct heat.
2. Remove from heat, cool to 60C, add the 16 g fragrance blend, and stir
gently for 2 minutes so it binds without air bubbles.
3. Pour slowly at about 55C into the warmed jar, centre the wick with a
holder, and leave undisturbed at room temperature until set.
4. Cure 10 days before first burn for a fuller woody throw; trim wick to 5 mm.

Safety: burn on a heatproof surface, max 4 hours at a time, never unattended
or near curtains, children, or pets; stop with 10 mm wax left."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {out}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
