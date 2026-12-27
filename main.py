"""Write a one-line ramen recipe to /output/entry.txt."""

import os

LINE = 'Fry shrimp heads in 2 tbsp oil, strain; simmer shells, lemongrass in 1L water 12 min; season 350ml fish sauce, sugar, lime; noodles 120g, 2 min; shrimp, herbs, 6-min egg, head oil.'


def main() -> None:
    # Gate: one line only, 1..200 characters, no trailing newline.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
