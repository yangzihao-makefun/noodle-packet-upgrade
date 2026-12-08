import os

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
