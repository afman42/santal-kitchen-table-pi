import os
import re

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "entry.txt")
text = open(path, encoding="utf-8").read()
errors = []
if not 1 <= len(text) <= 1000:
    errors.append(f"length {len(text)} outside 1..1000")
low = text.lower()
for note in ["sandalwood", "cardamom", "iris", "violet", "ambrox", "leather", "papyrus", "cedar"]:
    if note not in low:
        errors.append(f"missing note: {note}")
if "100" not in text:
    errors.append("missing 100 g total")
if not re.search(r"macerat|curing|cure", low) or not re.search(r"\b(4|four) weeks?\b", low):
    errors.append("missing curing/maceration duration")
if "patch test" not in low:
    errors.append("missing patch test")
if errors:
    raise SystemExit("FAIL: " + "; ".join(errors))
print(f"PASS chars={len(text)}")
print(text)
