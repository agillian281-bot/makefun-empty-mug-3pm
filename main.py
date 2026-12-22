"""Entry for make.fun bounty: Empty Mug, 3 PM: One Text, 160 Characters.

The brief asks for one text of at most 160 characters, written in the
voice of the empty mug itself at 3 p.m. on a workday.
"""

ENTRY = (
    "3 p.m. Empty since the standup, and you keep lifting me like hope "
    "is a beverage. Refill me before I start rattling every time you "
    "sigh at that spreadsheet."
)


def main() -> None:
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters, over the 160 limit"
    assert "\n" not in ENTRY, "entry must be a single text"
    print(ENTRY)


if __name__ == "__main__":
    main()
