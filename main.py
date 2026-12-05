#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line promoting Indonesia to /output/entry.txt.
Python standard library only; no network; deterministic.
"""

import os

# The line is one day's arc — morning, noon, night — so the three
# concrete images read as a single trip, not a destination list.
# The booking call ("book it before they do") is the point of the
# line; the group-chat angle keeps it fresh instead of a travel cliché.
MORNING = "Sunrise over an active volcano"
NOON = "reef sharks by noon"
NIGHT = "grilled fish for dinner"
HOOK = (
    "Indonesia is the trip your group chat keeps talking about, "
    "so book it before they do."
)

LINE = f"{MORNING}, {NOON}, {NIGHT} \u2014 {HOOK}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
