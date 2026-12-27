"""
The Oatmeal Did Not Consent - a polite microwave sign for make.fun.

Office microwaves collect evidence.
Every splatter tells a story nobody asked to hear.
Curry leaves a golden constellation.
Soup leaves a small weather system.
Fish leaves a legal dispute.
The next person arrives innocently.
They carry plain oatmeal and modest hopes.
They open the door expecting breakfast.
Instead they meet yesterday's lunch, still decorating.
That oatmeal never agreed to this encounter.
It did not consent to curry.
It did not consent to cumin perfume.
It did not consent to orange freckles.
Politeness begins with a damp paper towel.
A thirty second wipe restores civilization.
It also protects innocent porridge everywhere.
Dearest coworker is the kindest possible address.
Love softens the accusation into a request.
Splatter names the crime without naming criminals.
Consent gives the joke its modern sting.
Curry versus oatmeal is instantly visual.
Everyone has opened that dreaded door.
Everyone has silently judged the previous chef.
This sign judges gently, then forgives.
Wipe, smile, and let breakfast remain breakfast.
May every bowl leave tasting only like itself.
Revision note: the curry stays with its owner, the oatmeal stays innocent,
and the shared microwave stays a place of small, wipeable kindnesses.
"""

import os
from pathlib import Path

TEXT = "Dearest coworker, wipe your splatter with love; the next person's oatmeal did not consent to your curry."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
