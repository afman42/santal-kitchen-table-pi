import os

# (name, grams, role) for the perfume concentrate
CONCENTRATE = [
    ("Australian sandalwood oil", 4.70, "creamy core"),
    ("Iso E Super", 2.90, "woody glow"),
    ("hedione", 1.10, "airy lift"),
    ("orris butter 10% in DPG", 1.10, "iris"),
    ("Virginia cedarwood oil", 1.05, "cedar"),
    ("ethylene brassylate", 1.00, "musk"),
    ("ambroxan", 0.90, "ambrox powder"),
    ("cypriol/nagarmotha oil", 0.60, "papyrus"),
    ("violet leaf absolute 10% in DPG", 0.55, "violet"),
    ("bergamot FCF oil", 0.50, "top lift"),
    ("cardamom oil", 0.45, "spice lift"),
    ("birch tar 10% in DPG", 0.15, "leather trace; never neat"),
]
ALCOHOL_G = 85.00

concentrate_g = sum(round(g * 100) for _, g, _ in CONCENTRATE) / 100
total_g = round(concentrate_g + ALCOHOL_G, 2)
assert concentrate_g == 15.00, concentrate_g
assert total_g == 100.00, total_g

TEXT = """Santal 33 Kitchen Table: 100 g EDP, 15%
Oils 15.00 g: sandalwood 4.70, Iso E Super 2.90, hedione 1.10, orris 10%/DPG 1.10 (iris), cedarwood 1.05, musk 1.00, ambroxan 0.90 (ambrox), cypriol 0.60 (papyrus), violet leaf 10%/DPG 0.55, bergamot FCF 0.50, cardamom 0.45, birch tar 10%/DPG 0.15 (leather). Plus 96% ethanol 85.00 = 100.00 g.

1) Gear: 0.01 g scale, beaker, amber sprayer, gloves.
2) Dissolve ambroxan, musk in alcohol (warm tap water bath if it clumps; no flame).
3) Base-first: sandalwood, Iso E, cedar, cypriol; then iris, violet, hedione; then cardamom, bergamot, birch tar; stir 1 min.
4) Bottle, cap, date-label.

Cure sealed 4 weeks, cool dark; shake daily week 1, weekly after; blotter-test weeks 2 and 4. Cloudy: rest 48 h, decant.

Safety: patch test, 1 spray inner elbow, wait 24-48 h; stop if red, itchy, burning. Off eyes, lips, broken skin; flammable till dry, no flame; away from kids, pets; don't ingest. Follow SDS/IFRA limits; if bergamot grade unsure, no sun 12 h."""

if __name__ == "__main__":
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
