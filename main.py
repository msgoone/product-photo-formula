import os

ENTRY = (
    "FORMULA (fill 6 slots): Square 1:1 studio photo of [1 PRODUCT: name+material+color], "
    "centered, filling 80% frame, on [2 BACKGROUND: seamless matte ___], "
    "[3 ANGLE: straight-on / 45-degree three-quarter / top-down], "
    "[4 LENS: 85mm, f/8, tack-sharp label], "
    "[5 LIGHT: softbox left 45 degrees, white reflector right, no harsh shadow], "
    "[6 STYLE: clean e-commerce, true color, subtle reflection]. "
    "Keep exact shape/logo/label; remove dust, glare, clutter, props, people, watermark. "
    "EXAMPLE: Square 1:1 studio photo of amber glass dropper bottle, matte black cap, "
    "centered, filling 80% frame, seamless matte cream, 45-degree three-quarter, 85mm f/8, "
    "softbox left, reflector right, clean e-commerce, true color, subtle reflection."
)


def main():
    words = len(ENTRY.split())
    assert 1 <= words < 120, words
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"{words} words, {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
