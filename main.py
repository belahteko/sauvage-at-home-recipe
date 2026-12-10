#!/usr/bin/env python3
"""Write the Sauvage-at-home DIY recipe entry to /output/entry.txt.

Gate (sealed scorer): UTF-8 text, 1-1000 characters, not only whitespace.
ENTRY_OUT overrides the output path for local testing.
"""

import os
from pathlib import Path

ENTRY = """Fresh-Spiced Ambroxan, 30 g at 15% (inspired-by, not the original)
Weigh the concentrate (4.50 g, 0.01 g scale): FCF Calabrian bergamot oil 1.62 g, lavender oil 0.90 g, Sichuan pepper oil 0.315 g, star anise oil 0.09 g, ambroxan (Ambrox Super) 1.35 g, vanilla absolute 0.225 g.
Order: warm 25.50 g perfumer's alcohol (190-proof/SDA) in a water bath off the heat; stir in ambroxan until dissolved, then vanilla. Add lavender, star anise and pepper, then bergamot last. Cap, shake, macerate 3–4 weeks dark and cool, shaking daily for week 1; chill 24 h and paper-filter only if cloudy. This is 15% fragrance by weight.
Why it tracks: bright bergamot opens; pepper gives tingle over clean lavender, anise only a sweet-spice shadow; ambroxan carries the dry mineral-woody trail, vanilla softens it.
Safety: patch-test 24 h; use FCF bergamot, follow suppliers' IFRA limits, gloves and ventilation, keep flammable alcohol from flame/heat, label/date, store dark/cool, avoid broken skin and eyes."""


def check_entry(text: str) -> str:
    """Fail loudly if the entry would miss the gate or a required element."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters; gate allows 1-1000")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    required = (
        "bergamot", "Sichuan pepper", "lavender", "star anise",
        "ambroxan", "vanilla", "macerate", "15%",
        "patch-test", "flammable", "ventilation",
    )
    missing = [term for term in required if term not in text]
    if missing:
        raise ValueError(f"entry is missing required elements: {missing}")
    # The printed weights must really add up: concentrate 4.50 g in a
    # 30.00 g batch is the claimed 15% final concentration.
    concentrate_g = 1.62 + 0.90 + 0.315 + 0.09 + 1.35 + 0.225
    if abs(concentrate_g - 4.50) > 1e-9:
        raise ValueError(f"concentrate weights sum to {concentrate_g} g, not 4.50 g")
    if abs(concentrate_g / (concentrate_g + 25.50) - 0.15) > 1e-9:
        raise ValueError("dilution does not reach 15% by weight")
    return text


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(check_entry(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
