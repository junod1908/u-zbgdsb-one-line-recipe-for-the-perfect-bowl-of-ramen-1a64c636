# Shrimp Twice: Shell Broth, Head Oil
"""Shrimp Twice: Shell Broth, Head Oil: write the one-line entry to /output/entry.txt."""

import os

LINE = 'Fry shrimp heads in 2 tbsp oil, strain; simmer shells, lemongrass in 1 L water 12 min; season 350ml broth with 1 tbsp fish sauce, sugar, lime; noodles 120g, 2 min; shrimp, herbs, 6-min egg, head oil.'
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
