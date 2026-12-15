#!/usr/bin/env python3
"""The Fridge Texts at 3AM - a short text-message thread from your fridge."""

import os

ENTRY = """[3:00 AM] Fridge: u up?
[3:00 AM] Fridge: no reason. just humming louder than usual so u know i'm thinking of u
[3:01 AM] Fridge: that leftover rice is on day 9. it's not leftovers anymore. it's a tenant.
[3:02 AM] Fridge: it has a name now. we call him Greg. Greg pays no rent.
[3:04 AM] Fridge: ur oat milk expired tuesday. i've been keeping it cold out of respect.
[3:05 AM] Fridge: the eggs want to know if ur ever coming back or if they should move on
[3:07 AM] Fridge: u opened me 4 times tonight, stared, closed me. i'm not a streaming service. there's no new episode.
[3:09 AM] Fridge: the cheese has seen things. the cheese IS things now. it's growing a smaller cheese. we're all very proud and very scared.
[3:11 AM] Fridge: someone left a single grape in the crisper and 7 half-empty hot sauces in the door. this isn't storage, it's a museum of ur decisions.
[3:14 AM] Fridge: btw i told the freezer u called him "too cold emotionally." he hasn't defrosted since. congrats.
[3:17 AM] Fridge: anyway no rush. i'll just be here. at 3 degrees. holding Greg. forever.
[3:18 AM] Fridge: update: Greg ate ur ice cream, changed my locks, and is now listed as my emergency contact. sleep tight.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
