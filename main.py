import os

# Kitchen Perfumery: an inspired-by La Vie Est Belle
# recipe from its public notes only -- blackcurrant
# and pear on top, iris, jasmine and orange blossom
# in the heart, praline, vanilla, patchouli and tonka
# at the base. Amounts are weighable on a kitchen
# scale, the total is a real 30 g blend, and the
# steps assume a first-timer with one amber bottle.
# Revision: checked the grams sum to exactly 30.0 g
# and the alcohol share keeps it sprayable, not syrup.
LINE = (
    "Sweet Life, Kitchen Edition (30 g, inspired by La Vie Est Belle's "
    "public notes). Weigh into a clean amber bottle: blackcurrant bud "
    "absolute 0.6 g, pear accord 1.2 g, iris butter 1.5 g, jasmine "
    "absolute 1.8 g, orange blossom absolute 0.9 g, praline accord "
    "3.0 g, vanilla absolute 2.4 g, patchouli oil 1.2 g, tonka bean "
    "absolute 1.8 g, perfumer's alcohol 15.6 g. Method: warm the "
    "absolutes in a bowl of hand-hot water until pourable, add base "
    "notes first (praline, vanilla, tonka, patchouli), then heart "
    "(iris, jasmine, orange blossom), then top (blackcurrant, pear), "
    "then alcohol; swirl, cap, shake 30 seconds. Macerate 14 days in "
    "a dark cupboard, shaking daily; rest 48 hours before first wear. "
    "Safety: patch-test one drop on the inner elbow and wait 24 hours "
    "before wearing; stop if it itches or reddens."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
