#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes."""

import os

ENTRY = """Inspired-by Black Opium, beginner 50g batch (~55ml, not the original):
Weigh into a bottle (0.1g scale): black coffee CO2 extract 1.5g; vanilla absolute 2.0g; jasmine absolute 10% in ethanol 1.5g; orange blossom absolute 10% 1.5g; pear accord 1.0g; pink pepper oil 10% 0.5g; light patchouli oil 0.5g; cedarwood oil 0.5g; perfumer's alcohol (96% ethanol/SDA) 41.0g.
Steps: gloves, no flames, fresh pipette each, tare between adds. Add alcohol, then vanilla, coffee, patchouli, cedar; swirl till thick vanilla/coffee dissolve. Add jasmine, orange blossom, pear, pink pepper; cap, shake 30s, label date. Macerate dark+cool 2 weeks (shake daily week 1), cure 1-2 weeks more. Paper-filter if cloudy, decant to spray, test on paper first.
Safety: 10% dilutions keep potent florals/pink pepper beginner-safe; follow supplier IFRA limits. Flammable: keep from heat, eyes, children. Patch-test a dab inside the elbow, wait 24-48h; skip if red/itchy/burning, never on broken skin."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(script_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
