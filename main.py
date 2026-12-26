"""Shrimp Twice - one-line ramen recipe entry writer."""

LINE = (
    "Simmer 300g shrimp shells in 1L water 12 min, strain; "
    "add 1 tbsp shoyu tare to 350ml broth; "
    "cook 120g thin noodles 2 min; "
    "top shrimp, scallion, 6-min egg; "
    "drizzle oil from shrimp heads fried crisp."
)


# Gate: exactly one line, 1..200 characters, no newline characters.
def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert "\r" not in LINE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
