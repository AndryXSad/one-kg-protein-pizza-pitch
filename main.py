"""Pitch the 1 kg High-Protein Pizza -- make.fun entry.

The program writes one short pitch text to ``entry.txt`` inside the
output directory (``$MAKEFUN_OUTPUT_DIR`` when set, else ``/output``).
The sealed gate accepts UTF-8 text of 1 to 600 characters; this pitch
is 596 characters.

Design (written from the brief, not copied from any earlier entry):
- Lead with the hook: a whole kilo of pizza carrying ~140 g protein.
- Make the protein concrete with weighed ingredients and amounts that
  add up believably: flour + Greek-yogurt dough, mozzarella + parmesan,
  and seared chicken breast.  Rough protein maths: dough ~54 g (flour
  28 + yogurt 20 + egg 6), cheeses ~40 g (mozzarella 26 + parmesan 14),
  chicken ~47 g, sauce ~2 g -- about 143 g in a ~1 kg pizza, so
  "roughly 140 g" is honest, not inflated.
- Sell the eating: soft inside, blistered and crisp outside, bubbling
  and golden, smelling like a pizzeria rather than a protein shake.
- Keep it practical: shop-bought ingredients, one home oven, 12 minutes
  at 250 C, no protein powder, no special equipment.
- Close with a clear voice: bake it tonight, because a kilo of pizza
  can finally be the meal training actually wants.
"""

import os

PITCH = (
    "One kilo of pizza, 140 grams of protein, zero compromise. "
    "The dough is 280 g bread flour kneaded with 200 g fat-free Greek "
    "yogurt and one egg \u2014 soft inside, blistered and crisp outside. "
    "On top: 150 g passata, 120 g mozzarella, 40 g parmesan, and 150 g "
    "sliced chicken breast, seared first so it stays juicy. "
    "That is roughly 140 g of protein in the whole kilo \u2014 a day's "
    "worth in four honest slices. "
    "Twelve minutes in a home oven at 250\u00b0C and it comes out bubbling, "
    "golden, smelling like a pizzeria, not a shake. "
    "Bake it tonight: a kilo of pizza can finally be the meal your "
    "training actually wants."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = PITCH.strip()
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"pitch must be 1-600 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("pitch must not be only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("pitch must be one plain-text paragraph, no line breaks")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back exactly as the sealed gate will: UTF-8, 1-600 chars.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("round-trip check failed: entry.txt differs from pitch")
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
