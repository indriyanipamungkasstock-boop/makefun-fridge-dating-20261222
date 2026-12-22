"""Your Fridge Writes Your Dating Profile.

Writes exactly one funny line -- the dating profile this fridge would
write about its owner, based on what is inside it -- to /output/entry.txt.

The line is a single sentence (under the 200-character gate), in the
fridge's own voice, built from specific observations: the Sunday
meal-prep forgotten by Tuesday, the 2am door-opening stare, the jars
of mustard, and the expired yogurt.
"""

import os

ENTRY = (
    "Swipe right if you love a man who meal-preps on Sunday, forgets it "
    "by Tuesday, and opens me at 2am just to stare \u2014 I'm cold, I'm "
    "full of mustard, and he's 40% expired yogurt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
