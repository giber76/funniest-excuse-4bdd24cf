"""Write one funny excuse for being late to work.

The line pairs a concrete, visual obstacle with a small wordplay payoff:
the goose acts like a creditor, and the detour becomes the payment.
It is 98 characters, inside the 140-character cap.
"""

import os

LINE = (
    "Sorry I'm late \u2014 a goose blocked my way in, stared like I owed "
    "it money, and I paid with a detour."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
