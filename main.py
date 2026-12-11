"""Three supermarket staples, one patient pan, a bistro plate."""

import os
from pathlib import Path

# The luxury here is technique, not shopping: rendering chicken skin
# slowly in its own fat gives the crackle expensive kitchens charge
# for, and a short butter baste plus flaky salt at the end seasons
# the meat without softening that skin. Naming the minutes and the
# untouched sear makes the trick something anyone can repeat tonight.
RECIPE = (
    "Sear chicken thighs skin-down in a dry hot pan 12 minutes "
    "untouched; flip, baste 2 minutes in foaming butter, finish with "
    "flaky salt — skin like glass."
)


def emit() -> None:
    if not 1 <= len(RECIPE) <= 160:
        raise ValueError(f"recipe line is {len(RECIPE)} characters")
    if "\n" in RECIPE:
        raise ValueError("recipe must stay on one line")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
