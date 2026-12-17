"""Write one funny excuse for being late to work.

Revision: the goose now honks like a debt collector at the door and
accepts the detour as payment — a clearer visual, a sharper payoff,
and still one line at 106 characters, inside the 140-character cap.
"""

import os

LINE = (
    "Sorry I'm late \u2014 a goose blocked the door, honked like a debt "
    "collector, and accepted a detour as payment."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    assert LINE.startswith("Sorry I'm late")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
