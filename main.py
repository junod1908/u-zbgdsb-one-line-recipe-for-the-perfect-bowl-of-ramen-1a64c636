"""Write a one-line ramen recipe to /output/entry.txt."""

import os

LINE = (
    "Simmer 300g shrimp shells in 1L water 12 min, strain; add 1 tbsp "
    "shoyu tare to 350ml broth; cook 120g thin noodles 2 min; top shrimp, "
    "scallion, 6-min egg; drizzle oil from shrimp heads fried crisp."
)


def main() -> None:
    # Gate: exactly one line, 1..200 characters, no trailing newline.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
