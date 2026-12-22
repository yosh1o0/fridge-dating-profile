"""The fridge writes its owner's dating profile (<= 200 characters).

Draft candidates:
  1. Loyal human seeks partner: opens fridge at midnight, fears
     commitment to leftovers, brings snacks to every relationship.
  2. Opens me at 2 a.m. hoping new food spawned, talks to expired
     yogurt like it's a roommate, shares fries but never the last
     slice. I'm the cold one; he's the red flag.
  3. He labels nothing, dates everything, and still eats it. Looking
     for someone who can love him past his expiration date.
"""

import os
from pathlib import Path

# Revision: candidate 1 could be written by anyone; it barely uses the
# fridge's point of view. Candidate 2 is told from inside the fridge
# (2 a.m. visits, expired yogurt as roommate) and ends on the fridge
# judging its owner -- the colder narrator is the joke.
TEXT = (
    "Opens me at 2 a.m. hoping new food spawned, talks to expired "
    "yogurt like it's a roommate, shares fries but never the last "
    "slice. I'm the cold one; he's the red flag."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
