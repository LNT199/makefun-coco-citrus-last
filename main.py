import os
from pathlib import Path

ENTRY = """Kitchen-Table Paris — a Coco Mademoiselle-inspired perfume
Beginner-friendly, mixed in one afternoon at home. Makes 10 ml.
You need: amber spray bottle, pipette, about 8.5 ml perfumer's alcohol (or 190-proof vodka).
1. Base first: patchouli 8 drops, white musk 8, vanilla 5, vetiver 3. Swirl.
2. Heart: May rose 10, jasmine 8, lychee fragrance oil 5. Lychee bridges the rose so it never turns soapy.
3. Top last: Sicilian orange 14, bergamot 10. Citrus added last keeps the opening sparkling.
Top up with the alcohol, cap, shake 30 seconds. Rest only 24 hours in a dark cupboard, shake once, patch-test, then spray.
Bright orange first, a rose-lychee heart, then a soft patchouli-musk dry-down."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    path = Path(out) if out.endswith(".txt") else Path(out) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
