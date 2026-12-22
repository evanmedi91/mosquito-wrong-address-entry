"""Wrong Address -- the mosquito that found you at 3 a.m.

Writes one line (91 characters, inside the 1-100 gate) to
/output/entry.txt, spoken by the mosquito and naming all
three required things: the time (3 a.m.), the place in the
room (by the bedroom fan) and the bite spot (the left
ankle) -- chosen so every slap lands at the wrong address.
Revised after a local run: 91 characters, under the gate.
"""

import os

LINE = (
    "3 a.m. by the bedroom fan, I bit your left ankle so "
    "you'd slap the wrong address all night."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 100
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
