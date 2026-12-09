"""Madam Moiselle DIY perfume recipe (make.fun entry).

Writes one short recipe text to entry.txt inside MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset). The recipe names all twelve
public notes of Madam Moiselle, gives drop counts per layer in 10 ml
of jojoba, the maceration step and a patch-test safety note, and closes
with one concrete sensory image.
"""

import os

# Drops per note, grouped by layer. Counts are drops into 10 ml jojoba.
TOP = [("orange", 3), ("mandarin", 3), ("bergamot", 2), ("orange blossom", 2)]
HEART = [("rose", 4), ("jasmine", 3), ("ylang ylang", 2), ("mimosa", 2)]
BASE = [
    ("patchouli", 2),
    ("white musk", 2),
    ("vanilla", 2),
    ("vetiver", 2),
    ("tonka", 1),
    ("opoponax", 1),
]

CARRIER = "10ml jojoba"
CLOSING = "pressed roses drying inside a borrowed library book."

# Gate bounds from the competition kit (entry.txt must be 1-280 chars).
MIN_CHARS = 1
MAX_CHARS = 280

# Layers in pour order: name paired with its (note, drops) list.
LAYERS = [("top", TOP), ("heart", HEART), ("base", BASE)]

REQUIRED_NOTES = [
    "orange",
    "mandarin",
    "bergamot",
    "orange blossom",
    "rose",
    "jasmine",
    "ylang",
    "mimosa",
    "patchouli",
    "white musk",
    "vanilla",
    "vetiver",
    "tonka",
    "opoponax",
]


def layer_text(name, notes):
    """Render one layer as 'name 3 orange,3 mandarin, ...'."""
    parts = ",".join(f"{count} {note}" for note, count in notes)
    return f"{name} {parts}"


def build_recipe():
    """Assemble the full one-line recipe."""
    layers = "; ".join(layer_text(name, notes) for name, notes in LAYERS)
    steps = "macerate 4 weeks, shake daily; patch-test"
    return f"{CARRIER}: {layers}; {steps}; {CLOSING}"


def validate(text):
    """Gate check: 1-280 chars and every required note named."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"recipe is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    if missing:
        raise ValueError(f"missing notes: {', '.join(missing)}")
    if not text.strip():
        raise ValueError("recipe is blank")


def main():
    text = build_recipe()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
