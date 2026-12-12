#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes the DIY inspired-by recipe to /output/entry.txt.
Standard library only; no network; deterministic output.
"""

from pathlib import Path

# Recipe arithmetic (checkable): base 4+5+2+3+2 = 16 drops, heart 6+3 = 9,
# top 2+4 = 6; 16+9+6 = 31 drops at ~0.05 mL/drop = ~1.5 mL concentrate.
# 1.5 mL in 10 mL total = 15% fragrance (eau de parfum strength).
ENTRY = """BR540 at home \u2014 an original inspired-by blend, not the commercial formula.

CONCENTRATE \u2014 31 drops (about 1.5 mL) in a 10 mL dark-glass bottle, in this order:
Base: fir balsam 4, cedarwood 5, oakmoss absolute 2, ambroxan 10% 3, sugar-cane accord 2.
Heart: amberwood 6, ambergris accord (ambrette seed) 3.
Top: saffron absolute 2, jasmine sambac 4.

DILUTE: add 8.5 mL perfumer's alcohol to 10 mL total \u2014 15% fragrance, eau de parfum strength. Cap, swirl, label with the date.

MACERATE: 4 weeks in a cool, dark cupboard; swirl twice a week. Ready when the sharp alcohol edge is gone and the scent turns round, sweet-woody and warm. Sniff at 2 weeks, judge at 4.

WEAR: patch-test once on the inner wrist; 1\u20132 sprays on pulse points (neck, wrists), do not rub. STORE: dark glass, cool and dark, away from heat and light; use within 12 months.

SOURCE: all nine materials from any perfumery supplier (online aromachemical shops).
"""


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
