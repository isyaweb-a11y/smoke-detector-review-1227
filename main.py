"""Smoke detector restaurant review: one line, written to /output/entry.txt."""

import os

# Revised line (draft ran 186 chars, over the 180 gate): alarm voice
# first for the instant laugh, then the three beats of a restaurant
# review (ambience, cuisine, service) so it reads as a critique, not
# just a noise. Bacon fog and twice-cremated toast are the vivid,
# relatable kitchen images; the chef on a chair fanning the detector
# with a tea towel, blaming it for the cooking, is the punchline.
REVIEW = (
    "Beep. Beep. Beep. Ambience: bacon fog. "
    "Cuisine: toast cremated twice. "
    "Service: the chef on a chair, fanning me with a tea towel "
    "like I cooked it."
)


def main() -> None:
    line = REVIEW.strip()
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
