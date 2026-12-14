"""A tiny holiday for the socks that never matched."""

import os

HOLIDAY = "Second-Chance Sock Day"
RITUAL = "wear the odd socks from the drawer and thank them for waiting this long."


def announce() -> str:
    # No parade required, just gratitude and mismatched feet.
    return ": ".join([HOLIDAY, RITUAL])


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(announce())
