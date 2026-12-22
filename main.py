"""The dating profile your fridge would write for you, written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "Single, owns three expired yogurts and one heroic onion; looking for someone who will finally throw them out."
# - "Emotionally available, culinarily a cry for help: half a lemon, mystery sauce, and champagne for no occasion."
# - "I meal-prep on Sundays and order takeaway by Tuesday; swipe right if you can love the gap between those people."
# Critique: the first is funny but the fridge's evidence is thin, the second has the best contents, the third has the best character arc. Revision keeps the Sunday/Tuesday arc and stocks it with the second draft's contents.
LINE = 'Meal-preps on Sundays, orders takeaway by Tuesday; currently offering half a lemon, mystery sauce, and champagne for no occasion — swipe right to love both people.'


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
