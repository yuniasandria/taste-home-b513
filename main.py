"""Taste of Home: One Line, One Trick — entry program.

Writes the single home-recipe line to ENTRY_OUT when the grader sets it,
and always prints it to stdout. Deterministic, standard library only.
"""

import os

LINE = (
    "Mum's chicken soup tastes like home because she fries the garlic "
    "skin-on until it turns the colour of weak tea, then fishes out "
    "exactly half \u2014 the broth stays sweet, the kitchen smells like "
    "6 p.m. in 1998, and nobody's cold survives the second bowl."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "").strip()
    if out:
        parent = os.path.dirname(os.path.abspath(out))
        os.makedirs(parent, exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
