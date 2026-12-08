import os

# The noodle upgrade: bloom the seasoning, do not just stir it.
# Hot sesame oil wakes up the spice packet's aromatics.
# Peanut butter gives body, chili crisp gives heat and crunch.
# Starchy water emulsifies the sauce so it clings.
# Lime at the end cuts the richness like a restaurant bowl.
# One sentence, under the 180 character gate.

LINE = (
    "Bloom the seasoning in hot sesame oil with peanut butter and chili "
    "crisp, toss the noodles through off-heat with starchy water and "
    "lime, and it eats like a restaurant bowl."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
